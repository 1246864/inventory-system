# -*- coding: utf-8 -*-
"""
数据库操作模块
封装所有SQLite数据库操作，包括初始化、增删改查等
"""
import sys
import sqlite3
import os
from datetime import datetime


# 数据库文件路径 - 固定在程序运行目录
# PyInstaller打包路径处理 - 数据库文件必须放在exe同级目录
if getattr(sys, 'frozen', False):
    # 打包后的路径 - 使用exe所在目录
    DB_DIR = os.path.dirname(sys.executable)
else:
    # 开发环境路径
    DB_DIR = os.path.dirname(os.path.abspath(__file__))

DB_FILE = os.path.join(DB_DIR, 'inventory.db')


def get_db_connection():
    """获取数据库连接"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    """初始化数据库表结构"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # 商品表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            spec TEXT,
            unit TEXT,
            cost_price REAL NOT NULL DEFAULT 0,
            sell_price REAL NOT NULL DEFAULT 0,
            stock INTEGER NOT NULL DEFAULT 0,
            remark TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # 入库记录表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inbound_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            total_amount REAL NOT NULL,
            remark TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')

    # 出库记录表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS outbound_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            total_amount REAL NOT NULL,
            remark TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')

    conn.commit()
    conn.close()


# ============ 商品表操作 ============

def get_all_products():
    """获取所有商品列表"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products ORDER BY id DESC')
    products = cursor.fetchall()
    conn.close()
    return products


def get_product_by_id(product_id):
    """根据ID获取商品"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
    product = cursor.fetchone()
    conn.close()
    return product


def add_product(name, spec, unit, cost_price, sell_price, remark=''):
    """新增商品"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO products (name, spec, unit, cost_price, sell_price, stock, remark)
        VALUES (?, ?, ?, ?, ?, 0, ?)
    ''', (name, spec, unit, cost_price, sell_price, remark))
    conn.commit()
    product_id = cursor.lastrowid
    conn.close()
    return product_id


def update_product(product_id, name, spec, unit, cost_price, sell_price, remark):
    """更新商品信息"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE products
        SET name = ?, spec = ?, unit = ?, cost_price = ?, sell_price = ?, remark = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    ''', (name, spec, unit, cost_price, sell_price, remark, product_id))
    conn.commit()
    conn.close()


def delete_product(product_id):
    """删除商品"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
    conn.commit()
    conn.close()


def update_product_stock(product_id, quantity_change):
    """更新商品库存（增加或减少）"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE products
        SET stock = stock + ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    ''', (quantity_change, product_id))
    conn.commit()
    conn.close()


# ============ 入库记录操作 ============

def get_inbound_records(start_date=None, end_date=None):
    """获取入库记录列表"""
    conn = get_db_connection()
    cursor = conn.cursor()

    if start_date and end_date:
        cursor.execute('''
            SELECT * FROM inbound_records
            WHERE date(created_at) BETWEEN ? AND ?
            ORDER BY created_at DESC
        ''', (start_date, end_date))
    else:
        cursor.execute('SELECT * FROM inbound_records ORDER BY created_at DESC')

    records = cursor.fetchall()
    conn.close()
    return records


def get_inbound_records_by_product_id(product_id):
    """根据商品ID获取入库记录"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM inbound_records
        WHERE product_id = ?
        ORDER BY created_at DESC
    ''', (product_id,))
    records = cursor.fetchall()
    conn.close()
    return records


def add_inbound_record(product_id, product_name, quantity, unit_price, remark=''):
    """新增入库记录"""
    total_amount = quantity * unit_price

    conn = get_db_connection()
    cursor = conn.cursor()

    # 插入入库记录
    cursor.execute('''
        INSERT INTO inbound_records (product_id, product_name, quantity, unit_price, total_amount, remark)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (product_id, product_name, quantity, unit_price, total_amount, remark))

    # 更新商品库存
    cursor.execute('''
        UPDATE products
        SET stock = stock + ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    ''', (quantity, product_id))

    conn.commit()
    conn.close()


# ============ 出库记录操作 ============

def get_outbound_records(start_date=None, end_date=None):
    """获取出库记录列表"""
    conn = get_db_connection()
    cursor = conn.cursor()

    if start_date and end_date:
        cursor.execute('''
            SELECT * FROM outbound_records
            WHERE date(created_at) BETWEEN ? AND ?
            ORDER BY created_at DESC
        ''', (start_date, end_date))
    else:
        cursor.execute('SELECT * FROM outbound_records ORDER BY created_at DESC')

    records = cursor.fetchall()
    conn.close()
    return records


def get_outbound_records_by_product_id(product_id):
    """根据商品ID获取出库记录"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM outbound_records
        WHERE product_id = ?
        ORDER BY created_at DESC
    ''', (product_id,))
    records = cursor.fetchall()
    conn.close()
    return records


def add_outbound_record(product_id, product_name, quantity, unit_price, remark=''):
    """新增出库记录"""
    total_amount = quantity * unit_price

    conn = get_db_connection()
    cursor = conn.cursor()

    # 插入出库记录
    cursor.execute('''
        INSERT INTO outbound_records (product_id, product_name, quantity, unit_price, total_amount, remark)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (product_id, product_name, quantity, unit_price, total_amount, remark))

    # 更新商品库存
    cursor.execute('''
        UPDATE products
        SET stock = stock - ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    ''', (quantity, product_id))

    conn.commit()
    conn.close()


# ============ 统计查询 ============

def get_dashboard_stats():
    """获取仪表盘统计数据"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # 总商品数
    cursor.execute('SELECT COUNT(*) as count FROM products')
    total_products = cursor.fetchone()['count']

    # 当前库存总价值（库存数量 × 成本价）
    cursor.execute('SELECT SUM(stock * cost_price) as total_value FROM products')
    total_stock_value = cursor.fetchone()['total_value'] or 0

    # 今日入库总金额
    cursor.execute('''
        SELECT COALESCE(SUM(total_amount), 0) as total
        FROM inbound_records
        WHERE date(created_at) = date('now', 'localtime')
    ''')
    today_inbound = cursor.fetchone()['total']

    # 今日出库总金额
    cursor.execute('''
        SELECT COALESCE(SUM(total_amount), 0) as total
        FROM outbound_records
        WHERE date(created_at) = date('now', 'localtime')
    ''')
    today_outbound = cursor.fetchone()['total']

    conn.close()

    return {
        'total_products': total_products,
        'total_stock_value': round(total_stock_value, 2),
        'today_inbound': round(today_inbound, 2),
        'today_outbound': round(today_outbound, 2)
    }


def get_recent_records(limit=10):
    """获取最近入出库记录"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # 获取最近入库记录
    cursor.execute('''
        SELECT '入库' as type, * FROM inbound_records
        ORDER BY created_at DESC
        LIMIT ?
    ''', (limit,))
    inbound = cursor.fetchall()

    # 获取最近出库记录
    cursor.execute('''
        SELECT '出库' as type, * FROM outbound_records
        ORDER BY created_at DESC
        LIMIT ?
    ''', (limit,))
    outbound = cursor.fetchall()

    conn.close()

    # 合并并按时间排序
    all_records = list(inbound) + list(outbound)
    all_records.sort(key=lambda x: x['created_at'], reverse=True)

    return all_records[:limit]