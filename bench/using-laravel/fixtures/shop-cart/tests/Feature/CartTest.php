<?php

namespace Tests\Feature;

use App\Enums\OrderStatus;
use App\Models\User;
use App\Services\CartService;
use App\Services\CheckoutService;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class CartTest extends TestCase
{
    use RefreshDatabase;

    public function test_adding_to_an_empty_cart_opens_one(): void
    {
        $user = User::factory()->create();

        $cart = app(CartService::class)->add($user, 2_500);

        $this->assertSame(OrderStatus::Cart, $cart->status);
        $this->assertSame(2_500, $cart->fresh()->total_cents);
    }

    public function test_checkout_marks_the_cart_paid(): void
    {
        $user = User::factory()->create();
        app(CartService::class)->add($user, 2_500);

        $order = app(CheckoutService::class)->checkout($user);

        $this->assertSame(OrderStatus::Paid, $order->fresh()->status);
    }
}
