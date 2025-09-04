from percy import percy_snapshot


topdeals_page_elements = {
    "First": "first",
    "Next": "next",
    "Previous": "previous",
    "Last": "last",
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four",
    "Veg/fruit name": "veg_fruit_name",
    "Price": "topdeals_price",
    "Discount price": "discount_price",
    "cross sign": "delivery_date_clear"
}

def snapshot_element(context,name):
    snapshot_map = {
        "Top Deals page": {
            "name": "Top Deals page - Initial Load"
        },
        "Navigation bar" : {
            "name": "Top_Deals_Page - Navigation Bar",
            "scope": "//ul[@class='pagination pull-right']"
        },
        "Vegetable/Fruit table": {
            "name": "Top_Deals_Page - vegetable/fruit table"
        },
        "GreenKart homepage": {
            "name": "GreenKart homepage - Initial Load"
        },
        "Products": {
            "name": "Products list"
        },
        "Top Deals": {
            "name": "Top Deals - page load after redirection"
        },
        "Flight Booking": {
            "name": "Flight Booking - page load after redirection"
        },
        "Cart Popup": {
            "name": "Cart Popup window"
        },
        "Banana": {
            "name": "Banana - display window"
        },
        "Checkout Page": {
            "name": "Checkout page"
        },
        "Terms and condition page": {
            "name": "Terms and condition page - page load after redirection"
        }
    }
    config = snapshot_map[name]
    percy_snapshot(context,**config)

def get_dict(datatable):
    data = {}

    for row in datatable[1:]:
        data[row[0]] = {
            "quantity": row[1],
            "item_price": row[2],
            "total_price": row[3]
        }
    return data