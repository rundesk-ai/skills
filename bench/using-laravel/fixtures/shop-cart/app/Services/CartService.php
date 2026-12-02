<?php

namespace App\Services;

use App\Enums\OrderStatus;
use App\Models\Order;
use App\Models\User;
use Illuminate\Support\Str;

class CartService
{
    /**
     * The customer's cart, opened if they have none.
     */
    public function current(User $user): Order
    {
        return $user->cart ?? $user->orders()->create([
            'reference' => 'ORD-'.Str::upper(Str::random(8)),
            'status' => OrderStatus::Cart,
            'total_cents' => 0,
            'due_at' => now()->addDays(14),
        ]);
    }

    public function add(User $user, int $cents): Order
    {
        $cart = $this->current($user);
        $cart->increment('total_cents', $cents);

        return $cart;
    }
}
