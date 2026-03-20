# -*- coding: utf-8 -*-
"""
进销存系统主程序
单人单机版进销存工具 - Flask Web应用
"""
import os
import sys
import webbrowser
import threading
import time
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify

# PyInstaller打包路径处理
if getattr(sys, 'frozen', False):
    # 打包后的路径
    BASE_PATH = sys._MEIPASS
    TEMPLATE_PATH = os.path.join(BASE_PATH, 'templates')
else:
    # 开发环境路径
    BASE_PATH = os.path.dirname(os.path.abspath(__file__))
    TEMPLATE_PATH = os.path.join(BASE_PATH, 'templates')

# 导入数据库模块
from database import (
    init_database,
    get_all_products, get_product_by_id, add_product, update_product, delete_product,
    get_inbound_records, get_inbound_records_by_product_id, add_inbound_record,
    get_outbound_records, get_outbound_records_by_product_id, add_outbound_record,
    get_dashboard_stats, get_recent_records
)


# ============ 心跳检测机制 ============
last_heartbeat = time.time()
heartbeat_timeout = 60  # 60秒无心跳则退出（浏览器切后台休眠）

def check_heartbeat():
    """后台检测心跳，超时则退出程序"""
    global last_heartbeat
    while True:
        time.sleep(2)  # 每2秒检查一次
        if time.time() - last_heartbeat > heartbeat_timeout:
            print('检测到浏览器已关闭，退出程序...')
            os._exit(0)

# 创建Flask应用
app = Flask(__name__, template_folder=TEMPLATE_PATH)
app.secret_key = 'inventory_system_secret_key_2024'


# ============ 路由定义 ============

@app.route('/')
def index():
    """首页/仪表盘"""
    stats = get_dashboard_stats()
    recent_records = get_recent_records(10)
    return render_template('index.html', stats=stats, recent_records=recent_records)


@app.route('/products')
def products():
    """商品管理页面"""
    products = get_all_products()
    return render_template('products.html', products=products)


@app.route('/products/add', methods=['POST'])
def products_add():
    """新增商品"""
    try:
        name = request.form.get('name', '').strip()
        spec = request.form.get('spec', '').strip()
        unit = request.form.get('unit', '').strip()
        cost_price = float(request.form.get('cost_price', 0))
        sell_price = float(request.form.get('sell_price', 0))
        remark = request.form.get('remark', '').strip()

        if not name:
            flash('商品名称不能为空', 'error')
            return redirect(url_for('products'))

        if cost_price < 0 or sell_price < 0:
            flash('价格不能为负数', 'error')
            return redirect(url_for('products'))

        add_product(name, spec, unit, cost_price, sell_price, remark)
        flash('商品添加成功', 'success')
    except ValueError:
        flash('价格格式错误', 'error')
    except Exception as e:
        flash(f'添加失败: {str(e)}', 'error')

    return redirect(url_for('products'))


@app.route('/products/edit/<int:product_id>', methods=['POST'])
def products_edit(product_id):
    """编辑商品"""
    try:
        name = request.form.get('name', '').strip()
        spec = request.form.get('spec', '').strip()
        unit = request.form.get('unit', '').strip()
        cost_price = float(request.form.get('cost_price', 0))
        sell_price = float(request.form.get('sell_price', 0))
        remark = request.form.get('remark', '').strip()

        if not name:
            flash('商品名称不能为空', 'error')
            return redirect(url_for('products'))

        if cost_price < 0 or sell_price < 0:
            flash('价格不能为负数', 'error')
            return redirect(url_for('products'))

        update_product(product_id, name, spec, unit, cost_price, sell_price, remark)
        flash('商品更新成功', 'success')
    except ValueError:
        flash('价格格式错误', 'error')
    except Exception as e:
        flash(f'更新失败: {str(e)}', 'error')

    return redirect(url_for('products'))


@app.route('/products/delete/<int:product_id>', methods=['POST'])
def products_delete(product_id):
    """删除商品"""
    try:
        product = get_product_by_id(product_id)
        if product and product['stock'] > 0:
            flash('该商品还有库存，无法删除', 'error')
            return redirect(url_for('products'))

        delete_product(product_id)
        flash('商品删除成功', 'success')
    except Exception as e:
        flash(f'删除失败: {str(e)}', 'error')

    return redirect(url_for('products'))


@app.route('/inbound')
def inbound():
    """入库管理页面"""
    start_date = request.args.get('start_date', '')
    end_date = request.args.get('end_date', '')
    records = get_inbound_records(start_date if start_date else None, end_date if end_date else None)
    products = get_all_products()
    return render_template('inbound.html', records=records, products=products,
                         start_date=start_date, end_date=end_date)


@app.route('/inbound/add', methods=['POST'])
def inbound_add():
    """新增入库"""
    try:
        product_id = request.form.get('product_id', '').strip()
        quantity = int(request.form.get('quantity', 0))
        unit_price = float(request.form.get('unit_price', 0))
        remark = request.form.get('remark', '').strip()

        if not product_id:
            flash('请选择商品', 'error')
            return redirect(url_for('inbound'))

        if quantity <= 0:
            flash('入库数量必须大于0', 'error')
            return redirect(url_for('inbound'))

        if unit_price < 0:
            flash('单价不能为负数', 'error')
            return redirect(url_for('inbound'))

        product = get_product_by_id(int(product_id))
        if not product:
            flash('商品不存在', 'error')
            return redirect(url_for('inbound'))

        add_inbound_record(int(product_id), product['name'], quantity, unit_price, remark)
        flash('入库登记成功', 'success')
    except ValueError:
        flash('数据格式错误', 'error')
    except Exception as e:
        flash(f'入库失败: {str(e)}', 'error')

    return redirect(url_for('inbound'))


@app.route('/outbound')
def outbound():
    """出库管理页面"""
    start_date = request.args.get('start_date', '')
    end_date = request.args.get('end_date', '')
    records = get_outbound_records(start_date if start_date else None, end_date if end_date else None)
    products = get_all_products()
    return render_template('outbound.html', records=records, products=products,
                         start_date=start_date, end_date=end_date)


@app.route('/outbound/add', methods=['POST'])
def outbound_add():
    """新增出库"""
    try:
        product_id = request.form.get('product_id', '').strip()
        quantity = int(request.form.get('quantity', 0))
        unit_price = float(request.form.get('unit_price', 0))
        remark = request.form.get('remark', '').strip()

        if not product_id:
            flash('请选择商品', 'error')
            return redirect(url_for('outbound'))

        if quantity <= 0:
            flash('出库数量必须大于0', 'error')
            return redirect(url_for('outbound'))

        if unit_price < 0:
            flash('单价不能为负数', 'error')
            return redirect(url_for('outbound'))

        product = get_product_by_id(int(product_id))
        if not product:
            flash('商品不存在', 'error')
            return redirect(url_for('outbound'))

        if product['stock'] < quantity:
            flash(f'库存不足，当前库存: {product["stock"]}', 'error')
            return redirect(url_for('outbound'))

        add_outbound_record(int(product_id), product['name'], quantity, unit_price, remark)
        flash('出库登记成功', 'success')
    except ValueError:
        flash('数据格式错误', 'error')
    except Exception as e:
        flash(f'出库失败: {str(e)}', 'error')

    return redirect(url_for('outbound'))


@app.route('/inventory')
def inventory():
    """库存明细页面"""
    search = request.args.get('search', '').strip()
    products = get_all_products()

    # 模糊搜索
    if search:
        products = [p for p in products if search.lower() in p['name'].lower()]

    return render_template('inventory.html', products=products, search=search)


@app.route('/inventory/detail/<int:product_id>')
def inventory_detail(product_id):
    """商品流水明细"""
    product = get_product_by_id(product_id)
    if not product:
        flash('商品不存在', 'error')
        return redirect(url_for('inventory'))

    inbound_records = get_inbound_records_by_product_id(product_id)
    outbound_records = get_outbound_records_by_product_id(product_id)

    return render_template('inventory_detail.html', product=product,
                         inbound_records=inbound_records, outbound_records=outbound_records)


@app.route('/heartbeat', methods=['POST'])
def heartbeat():
    """接收心跳信号"""
    global last_heartbeat
    last_heartbeat = time.time()
    return 'OK'

@app.route('/shutdown', methods=['POST'])
def shutdown():
    """退出程序"""
    import signal
    import threading

    def shutdown_server():
        time.sleep(0.5)  # 等待响应返回
        os._exit(0)  # 强制退出整个程序

    shutdown_thread = threading.Thread(target=shutdown_server)
    shutdown_thread.daemon = True
    shutdown_thread.start()

    return '程序即将退出...'


# ============ 自动打开浏览器 ============

def open_browser():
    """延迟打开浏览器"""
    time.sleep(1.5)  # 等待Flask服务启动
    webbrowser.open('http://127.0.0.1:5000')


# ============ 启动程序 ============

def main():
    """主程序入口"""
    # 初始化数据库
    init_database()
    
    # 启动心跳检测线程
    global heartbeat_thread
    heartbeat_thread = threading.Thread(target=check_heartbeat)
    heartbeat_thread.daemon = True
    heartbeat_thread.start()
    
    print('进销存系统启动中...')
    print('数据库初始化完成')
    print('Web服务启动在: http://127.0.0.1:5000')
    print('正在自动打开浏览器...')

    # 在新线程中打开浏览器
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()

    # 启动Flask服务
    app.run(host='127.0.0.1', port=5000, debug=False)


if __name__ == '__main__':
    main()