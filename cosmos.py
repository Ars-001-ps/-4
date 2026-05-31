class Spaceship:
    def __init__(self, id, name, type_, status='available'):
        self.id = id
        self.name = name
        self.type_ = type_
        self.status = status

    def update_status(self, new_status):
        self.status = new_status


class Mission:
    def __init__(self, id, name, goal):
        self.id = id
        self.name = name
        self.goal = goal
        self.spaceships = []
        self.status = 'planned'

    def add_ship(self, spaceship):
        self.spaceships.append(spaceship)

 
class CrewMember:
    def __init__(self, member_id, name, role):
        self.member_id = member_id
        self.name = name
        self.role = role
