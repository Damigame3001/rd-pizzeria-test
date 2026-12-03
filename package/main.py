from rubber_duck_pizzeria import create_app

# RubberDuck Dev PR review smoke test.
app = create_app()

if __name__ == '__main__':
    app.run(debug=True,port=5000)

