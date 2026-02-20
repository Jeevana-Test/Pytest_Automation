from grocery_project.srcs.decorators import audit_logger
@audit_logger
def add_item(grocery_dict,item,quantity,price):
    if item in grocery_dict:
        grocery_dict[item]+=quantity
    else:
        grocery_dict[item]={"quantity":quantity,"price":price}
    return grocery_dict

@audit_logger

def remove_item(grocery_dict,item):
    if item in grocery_dict:
        del grocery_dict[item]
    return grocery_dict
@audit_logger
def update_item(grocery_dict,item,new_quantity):
    if item in grocery_dict:
       grocery_dict[item]["quantity"]=new_quantity
    return grocery_dict

@audit_logger
def calculate_total(grocery_dict):
    total=0
    for key,value in grocery_dict.items():
        qty=value["quantity"]
        price=value["price"]
        total+=qty*price
    return total

@audit_logger
def list_items(grocery_dict):
    if not grocery_dict:
        return " No items in the cart"
    output=""
    for item,details in grocery_dict.items():
        qty=details["quantity"]
        price =details["price"]
        output+=f"{item}:quantity={qty},price={price}\n"
    return output.strip()