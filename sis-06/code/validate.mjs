const quantityPattern = /^(?:[1-9]|[1-4][0-9]|50)$/u;

export function validate(params) {
  const quantities = params.getAll('quantity');
  const finishes = params.getAll('finish');
  if (quantities.length !== 1 || finishes.length !== 1) return null;

  const [rawQuantity] = quantities;
  const [finish] = finishes;
  if (!quantityPattern.test(rawQuantity)) return null;
  if (!['matte', 'gloss', 'foil'].includes(finish)) return null;

  return { quantity: Number(rawQuantity), finish };
}
