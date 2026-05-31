from flask import Flask, jsonify, request, abort
from cosmos import Spaceship

app = Flask(__name__)
spaceships = []

ship_416 = Spaceship(416, 'falcon', 'combat')
spaceships.append(ship_416)
ship_512 = Spaceship(512, 'spirit', 'combat')
spaceships.append(ship_512)


@app.get('/spaceships')
def get_ships():
    ships_data = []
    for ship in spaceships:
        ship_data = {
            'ship_id': ship.id,
            'ship_name': ship.name,
            'ship_type_': ship.type_,
            'ship_status': ship.status,
        }
        ships_data.append(ship_data)
    return jsonify(ships_data)


@app.post('/spaceships/name/<name>/type_/<type_>/id/<int:id>')
def create_spaceship(name, type_, id):
    new_ship = Spaceship(id=id, name=name, type_=type_)
    spaceships.append(new_ship)
    ship_data = {
        'id': new_ship.id,
        'name': new_ship.name,
        'type_': new_ship.type_,
        'status': new_ship.status,
    }
    return jsonify(ship_data)


@app.route('/spaceships/<int:id_ship>/<status_ship>', methods=['PATCH'])
def update_status_ship(id_ship, status_ship):
    for ship in spaceships:
        if id_ship == ship.id:
            ship.update_status(status_ship)
            ship_data = {
                'id': ship.id,
                'name': ship.name,
                'type_': ship.type_,
                'status': ship.status,
            }
            return jsonify(ship_data)
    else:
        abort(404, description='Корабль с таким id не найден.')


@app.delete('/spaceships/delete_ship/<int:id_ship>')
def delete_ship(id_ship):
    for ship in spaceships:
        if id_ship == ship.id:
            spaceships.remove(ship)
            return f'корабль {id_ship} был удален.'
    else:
        abort(404, description='Корабль с таким id не найден.')


if __name__ == '__main__':
    app.run(debug=True)
