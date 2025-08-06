from flask import Flask , jsonify , request , abort
app= Flask(__name__)

# in-memory database
items = [
         {'id': 1,"name":"Laptop","price":52000},
         {'id': 2,"name":"iphone","price":62000}
]

@app.route("/")
def home():
    return{"message":"Welcome to Flask API."}

#get all the items

@app.route("/items",methods=["GET"])
def getitems():
    return jsonify(items)
    


#Get item by ID
@app.route("/items/<int:itemid>",methods=["GET"])    
def getitem(itemid):
    item=next((i for i in items if i['id']==itemid),None)
    if item:
        return jsonify(item)
    abort(404,description="Items Not found!")

@app.route("/items",methods=["POST"])    
def createitems():
    data=request.json
    if not data or "name" not in data or "price" not in data:
        abort(404,description = "Invalid input")
    newid=items[-1]['id'] + 1 if items else 1
    item ={
        'id': newid,
        'name': request.json['name'],
        'price':float(request.json['price'])
    }
    items.append(item)
    return jsonify(item),201    

@app.route('/items/<int:itemid>', methods=['PUT'])
def update_item(itemid):
    item=next((i for i in items if i['id']==itemid),None)
    if item is None:
        abort(404)
    if not request.json:
        abort(404)

    item['name']=request.json.get('name',item['name'])
    item['price']=float(request.json.get('price',item['price'])) 
    return jsonify(item)

#Delete items
@app.route('/items/<int:itemid>', methods=['DELETE'])
def delete_item(itemid):
    global items
    item=[i for i in items if i['id']!=itemid]
    return jsonify({'message':"item deleted"})    



if __name__=="__main__":
    app.run(debug=True)    