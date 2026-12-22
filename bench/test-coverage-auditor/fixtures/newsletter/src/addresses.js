import { NotPossible } from './errors.js';

/** The one form an address is stored and looked up in. */
export function cleanAddress(typed) {
  const address = typed.trim().toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(address)) {
    throw new NotPossible('Please enter a full email address.');
  }
  return address;
}
