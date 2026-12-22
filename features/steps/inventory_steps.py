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

@given('the inventory contains "{name}" with quantity "{qty}"')
def inventory_with_product(context, name, qty):
    context.inventory = InventoryManager()
    context.inventory.add_product(name, int(qty))


@when('the user updates "{name}" to quantity "{qty}"')
def update_product(context, name, qty):
    context.result = context.inventory.update_quantity(name, int(qty))

@when('the user removes "{name}"')
def remove_product(context, name):
    context.result = context.inventory.remove_product(name)


@then('the removal should be rejected')
def rejected_removal(context):
    assert context.result is False

@then('the inventory does not show "{name}"')
def check_product_removed(context, name):
    assert name not in context.inventory.list_products()

@then('the update should be rejected')
def rejected_update(context):
    assert context.result is False