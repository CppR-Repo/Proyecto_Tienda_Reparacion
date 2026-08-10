from app import create_app

app = create_app()

if __name__ == '__main__':
    # Modo debug activo para ver cambios en tiempo real
    app.run(debug=True)
