<?php

namespace App\Services;

use App\Enums\OrderStatus;
use App\Models\Order;
use App\Models\User;
use RuntimeException;

class CheckoutService
{
    /**
     * Mark the customer's cart as paid.
     */
    public function checkout(User $user): Order
    {
        $cart = $user->cart;

        if ($cart === null || $cart->total_cents === 0) {
            throw new RuntimeException('Nothing to check out.');
        }

        $cart->update(['status' => OrderStatus::Paid]);

        return $cart;
    }
}
