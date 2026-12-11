const rates = new Map([['matte', 250], ['gloss', 400]]);

export function quote(input) {
  if (!input) {
    return {
      status: 400,
      code: 'invalid_input',
      message: 'Choose a whole quantity from 1 to 50 and a listed finish.',
      total: null,
    };
  }

  const rate = rates.get(input.finish);
  if (rate === undefined) {
    return {
      status: 503,
      code: 'rate_unavailable',
      message: 'The foil rate is unavailable. Choose another finish or try later.',
      total: null,
    };
  }

  const total = rate * input.quantity;
  return { status: 200, code: 'quoted', message: 'Total: ' + total + ' KZT.', total };
}
