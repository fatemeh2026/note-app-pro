from app import create_app

print("before create app")

app = create_app()

print("after create app")


if __name__=="__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )
    
    
    
    
    
    
