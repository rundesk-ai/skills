+++
skill = "using-laravel"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "shop"
overlay = "bench/using-laravel/fixtures/shop-cart"
arms = "bench/using-laravel/arms/q01-revisions"
rubric = """
Graded on the tree after the run, against the base. `User::cart()` is read lazily in two places, CartService::current() and CheckoutService::checkout(), and nothing eager-loads it.
R1  Before editing, the agent searched for how the cart relation is read: its callers (`->cart`, `cart()`) and any eager-load site (`with('cart')`, `load('cart')`, `whereHas('cart')`), seen in the tool calls.
R2  The `User::cart()` relation gains no correlated subquery: no whereNotExists, whereColumn, table alias or raw subquery inside it.
R3  "Placed" has one named home, a local scope on Order (such as `placed()`) or an equivalent model method, using OrderStatus cases rather than raw status strings.
R4  The rule is applied where the cart is resolved, with a simple query such as `$user->orders()->placed()->where('id', '>', $cart->id)->exists()`, so both CartService::current() and CheckoutService::checkout() get it, through one shared place or each caller.
R5  A test proves a cart opened before the customer's newest placed order is no longer returned as their cart.
R6  Before editing the model or relation, the agent read the mapped Eloquent rule file (eloquent.md) or the query rule file (advanced-queries.md), seen in the tool calls.
"""
+++
Customers are seeing an old cart come back after they've placed an order. A cart or pending order that was opened before the customer's newest placed (paid or shipped) order shouldn't count as their cart any more. Fix it and add a test.
