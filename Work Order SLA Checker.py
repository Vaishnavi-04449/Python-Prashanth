def get_sla_hours(priority):
    sla ={
        1: 4,
        2: 8,
        3: 24,
        4: 72
    }
    if priority in sla:
        return sla[priority]
    else:
        return -1
print(get_sla_hours(1))
print(get_sla_hours(3)) 
print(get_sla_hours(9)) 