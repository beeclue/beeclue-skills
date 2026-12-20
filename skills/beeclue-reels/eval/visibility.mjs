import assert from 'node:assert/strict'
import {mouthVisibility} from '../scripts/visibility.mjs'
const T=await import(process.argv[2] || 'three')
const camera=new T.PerspectiveCamera(50,1,.1,100)
camera.position.z=5
const mouth=new T.Object3D()
const blocker=new T.Mesh(new T.BoxGeometry(),new T.MeshBasicMaterial())
blocker.position.z=2
const test=mouthVisibility(T,camera,{host:mouth},[blocker],10)
test.sample(0)
blocker.visible=false
test.sample(1)
test.sample(2)
mouth.position.x=20
test.sample(3)
assert.deepEqual(test.visible.host,[[.1,.3]])
console.log('PASS occluded, visible, merged and out-of-frame')
