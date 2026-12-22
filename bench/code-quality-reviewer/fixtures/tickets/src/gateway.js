/** No answer in time; the gateway may or may not have done what it was asked. */
export class GatewayTimeout extends Error {}

const ATTEMPTS = 3;

/**
 * Asks the gateway up to three times and returns its answer, or throws the last GatewayTimeout.
 *
 * The gateway the server passes in has three methods, each of which may throw GatewayTimeout:
 *   charge({ cardToken, cents, reference }) resolves to true, or false when the card is declined;
 *   wasCharged(reference) resolves to whether a charge with that reference went through;
 *   refund({ chargeReference, cents, reference }) resolves once the refund is accepted.
 */
export async function ask(request) {
  for (let attempt = 1; ; attempt++) {
    try {
      return await request();
    } catch (error) {
      if (!(error instanceof GatewayTimeout) || attempt === ATTEMPTS) throw error;
    }
  }
}

export const chargeReference = (orderId) => `order-${orderId}`;
export const refundReference = (refundId) => `refund-${refundId}`;
