from flask import render_template

def list(ventas):
    # Renderiza la lista de ventas
    return render_template('ventas/index.html', ventas=ventas)

def create(clientes, productos):
    # Renderiza el formulario de creación de venta
    return render_template('ventas/create.html', clientes=clientes, productos=productos)

def edit(venta, clientes, productos):
    # Renderiza el formulario de edición de venta
    return render_template('ventas/edit.html', venta=venta, clientes=clientes, productos=productos)