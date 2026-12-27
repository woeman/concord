// Keeps Vassalia's army counts, dice numbers and arms whole at every zoom. They stay one size on screen while the land shrinks,
// so the ground used to cut off their lower edge. This draws them over the board. Vassalia's own fix does the same thing, so once
// that is live this changes nothing and can go.
(() => {
  if (!window.THREE) return;
  THREE.Sprite.prototype.onBeforeRender = (r, s, c, g, m) => { if (m.sizeAttenuation === false) m.depthTest = false; };
})();
