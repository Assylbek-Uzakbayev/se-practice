export function validate(params) {
  const quantities = params.getAll('quantity');
  const finishes = params.getAll('finish');
  if (quantities.length !== 1 || finishes.length !== 1) return null;

  const quantity = Number(quantities[0]);
  const finish = finishes[0];
  if (!Number.isInteger(quantity) || quantity < 1 || quantity > 50) return null;
  if (!['matte', 'gloss', 'foil'].includes(finish)) return null;

  return { quantity, finish };
}
