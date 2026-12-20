// Pass the host project's Three.js namespace and explicit opaque prop groups.
// Sample after posing and camera updates, once per frame in timeline order.
export function mouthVisibility(THREE, camera, mouths, props, fps) {
  if (!(fps > 0)) throw Error('Expected positive frame rate')
  const ray = new THREE.Raycaster()
  const visible = Object.fromEntries(Object.keys(mouths).map(k => [k, []]))
  const point = new THREE.Vector3()
  const active = obj => {
    for (let n=obj; n; n=n.parent) if (!n.visible) return false
    return true
  }
  let next = 0
  function sample(frame) {
    if (frame !== next) throw Error('Sample every frame starting at zero')
    next++
    camera.updateWorldMatrix(true,false)
    for(const prop of props) prop.updateWorldMatrix(true,true)
    for(const [role,mouth] of Object.entries(mouths)) {
      if (!active(mouth)) continue
      mouth.getWorldPosition(point)
      const ndc=point.clone().project(camera)
      if (![ndc.x,ndc.y,ndc.z].every(n => Math.abs(n)<=1)) continue
      ray.setFromCamera(ndc,camera)
      ray.far=point.distanceTo(ray.ray.origin)-0.001
      if (ray.intersectObjects(props,true).some(hit => active(hit.object))) continue
      const ranges=visible[role], last=ranges[ranges.length-1]
      if(last && last[1]===frame/fps) last[1]=(frame+1)/fps
      else ranges.push([frame/fps,(frame+1)/fps])
    }
  }
  return {sample,visible}
}
