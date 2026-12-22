from behave import given, when, then
from inventory import InventoryManager


@given('the inventory is empty')
def empty_inventory(context):
    context.inventory = InventoryManager()


@when('the user adds "{name}" with quantity "{qty}"')
def add_product(context, name, qty):
    context.inventory.add_product(name, int(qty))


@then('the inventory shows "{name}" with quantity "{qty}"')
def check_quantity(context, name, qty):
    actual = context.inventory.list_products().get(name)
    assert actual == int(qty), f"Expected {qty}, got {actual}"
