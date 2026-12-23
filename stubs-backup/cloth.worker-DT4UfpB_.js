self.onmessage = (event) => {
  const data = event.data;
  if (data && typeof data.id === 'number') {
    self.postMessage({
      type: 'unavailable',
      id: data.id,
      failure: { reason: 'unsupported' },
    });
  }
};
