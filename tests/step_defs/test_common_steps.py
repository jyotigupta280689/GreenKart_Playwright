from percy import percy_snapshot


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
        }
    }
    config = snapshot_map[name]
    percy_snapshot(context,**config)

