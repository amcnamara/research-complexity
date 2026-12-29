import Std

/- Algebra at a return and at a seam of source.md. Products are in travel
   order. The carrier, multiplication, unit and inversion are arbitrary. -/
namespace BasedPlat

class Group (G : Type) extends Mul G, OfNat G 1 where
  inv : G → G
  assoc (x y z : G) : x * y * z = x * (y * z)
  unitLeft (x : G) : 1 * x = x
  unitRight (x : G) : x * 1 = x
  invLeft (x : G) : inv x * x = 1
  invRight (x : G) : x * inv x = 1

variable {G : Type} [Group G]
open Group
local postfix:max "⁻¹" => Group.inv
attribute [local simp] assoc unitLeft unitRight invLeft invRight

@[local simp] theorem dropLeft (a b : G) : a⁻¹ * (a * b) = b := by
  rw [← assoc, invLeft, unitLeft]

@[local simp] theorem dropRight (a b : G) : a * (a⁻¹ * b) = b := by
  rw [← assoc, invRight, unitLeft]

theorem uniqueInv {a b : G} (h : a * b = 1) : a⁻¹ = b := by
  rw [← unitRight a⁻¹, ← h, dropLeft]

@[local simp] theorem inverseInverse (a : G) : a⁻¹⁻¹ = a :=
  uniqueInv (invLeft _)

@[local simp] theorem reverseProduct (a b : G) : (a * b)⁻¹ = b⁻¹ * a⁻¹ :=
  uniqueInv (by simp)

@[local simp] theorem inverseUnit : (1 : G)⁻¹ = 1 :=
  uniqueInv (unitLeft _ : (1 : G) * 1 = 1)

-- A return whose down prefixes match before this lane.
theorem capStep (q d D : G) :
    let t := (q * d)⁻¹ * (q * D)
    D = t⁻¹ * d * t ↔ D = d := by
  dsimp
  constructor
  · intro h
    have e := congrArg (fun r => D * r * D⁻¹) h
    simpa using e
  · intro h
    subst D
    simp

def sq (p : G) := p * p
def cube (p : G) := p * p * p
def fifth (p : G) := sq p * sq p * p
def base (h x : G) := h * x * h⁻¹
def second (p x : G) := (sq p)⁻¹ * x * sq p
def third (p x : G) := p * x * p⁻¹
def gen (p x : G) := sq p * x⁻¹

-- The two positive down crossings R₁ then R₂, and a product-parametrized rotation.
def pair (t : G × G × G) : G × G × G :=
  let (x, y, z) := t
  (y, z, z⁻¹ * (y⁻¹ * x * y) * z)

def prod3 (t : G × G × G) := t.1 * t.2.1 * t.2.2
def rotate (p : G) (t : G × G × G) : G × G × G :=
  (t.2.1, t.2.2, p⁻¹ * t.1 * p)

theorem productFixed (t : G × G × G) : prod3 (pair t) = prod3 t := by
  obtain ⟨x, y, z⟩ := t
  simp [prod3, pair]

theorem rotation (t : G × G × G) : pair t = rotate (prod3 t) t := by
  obtain ⟨x, y, z⟩ := t
  simp [prod3, pair, rotate]

def closed (x y z : G) : Prop :=
  let t := (x, y, z)
  pair (pair (pair (pair (pair t)))) = t

theorem closure {p x y z : G} (hp : x * y * z = p) :
    closed x y z ↔ z = third p x ∧ y = second p x ∧ z = second p y := by
  let t := (x, y, z)
  have ht : prod3 t = p := hp
  change pair (pair (pair (pair (pair t)))) = t ↔ _
  iterate 5
    rw [rotation]
    simp only [productFixed, ht]
  change rotate p (rotate p (rotate p (rotate p (rotate p t)))) = t ↔ _
  simp only [t, rotate, Prod.mk.injEq]
  constructor
  · rintro ⟨u, v, w⟩
    refine ⟨?_, ?_, ?_⟩
    · simpa [third, base] using congrArg (base p) u
    · simpa [second, sq] using v.symm
    · simpa [second, sq] using w.symm
  · rintro ⟨u, v, w⟩
    refine ⟨?_, ?_, ?_⟩
    · rw [u]
      simp [third]
    · simpa [second, sq] using v.symm
    · simpa [second, sq] using w.symm

-- Thus either side supplies the missing relation of the other presentation.
theorem cubeStep {p x y z : G} (hy : y = second p x) (hz : z = second p y) :
    cube (gen p x) * (x * y * z) = fifth p * p := by
  rw [hz, hy]
  simp [cube, gen, second, sq, fifth]

theorem readBack (h : G) {x y z : G} (hc : closed x y z) :
    let p := x * y * z
    let b := base h p
    let m := base h x
    let a := gen b m
    cube a = fifth b ∧ a⁻¹ * sq b = m ∧
    (base h⁻¹ m, base h⁻¹ (second b m), base h⁻¹ (third b m)) = (x, y, z) ∧
    base (h * p⁻¹) z = m ∧ h * p⁻¹ = b⁻¹ * h := by
  let p := x * y * z
  obtain ⟨e, f, g⟩ := (closure (p := p) rfl).mp hc
  have ha : cube (gen p x) = fifth p := by
    have h0 : cube (gen p x) * p = fifth p * p := cubeStep f g
    simpa using congrArg (fun w => w * p⁻¹) h0
  dsimp only
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · simpa [base, p, cube, gen, fifth, sq] using congrArg (base h) ha
  · simp [gen]
  · simp only [Prod.mk.injEq]
    refine ⟨?_, ?_, ?_⟩
    · simp [base]
    · simpa [p, base, second, sq] using f.symm
    · simpa [p, base, third] using e.symm
  · simpa [p, base, third] using congrArg (base (h * p⁻¹)) e
  · simp [base]

theorem writesThird {m a b : G} (ha : cube a = fifth b) (hm : a⁻¹ * sq b = m) :
    third b m = second b (second b m) := by
  have c : fifth b * a⁻¹ = a⁻¹ * fifth b := by
    rw [← ha]
    simp [cube]
  have e : fifth b * m = m * fifth b := by
    rw [← hm, ← assoc, c]
    simp [fifth, sq]
  simpa [fifth, sq, third, second] using
    congrArg (fun w => (sq b * sq b)⁻¹ * w * b⁻¹) e

theorem writeBack (h : G) {m a b : G} (ha : cube a = fifth b) (hm : a⁻¹ * sq b = m) :
    let x := base h⁻¹ m
    let y := base h⁻¹ (second b m)
    let z := base h⁻¹ (third b m)
    let p := x * y * z
    closed x y z ∧ base h x = m ∧ base h p = b ∧ gen (base h p) m = a ∧
    z = base (b⁻¹ * h)⁻¹ m ∧ h * p⁻¹ = b⁻¹ * h := by
  have ga : gen b m = a := by rw [← hm]; simp [gen]
  have c := cubeStep (p := b) (x := m) rfl (writesThird ha hm)
  rw [ga, ha] at c
  have pr : m * second b m * third b m = b := by
    simpa using congrArg (fun w => (fifth b)⁻¹ * w) c
  have hp : base h⁻¹ m * base h⁻¹ (second b m) * base h⁻¹ (third b m) = base h⁻¹ b := by
    simpa [base] using congrArg (base h⁻¹) pr
  dsimp only
  refine ⟨(closure hp).mpr ⟨?_, ?_, ?_⟩, ?_, ?_, ?_, ?_, ?_⟩
  · simp [base, third]
  · simp [base, second, sq]
  · simpa [base, second, third, sq] using congrArg (base h⁻¹) (writesThird ha hm)
  · simp [base]
  · rw [hp]; simp [base]
  · rw [hp]; simpa [base] using ga
  · simp [base, third]
  · rw [hp]; simp [base]

-- W is the whole raw traversal of the attached suffix. It centralizes z.
-- No commutation of its preferred longitude with its neighbor is assumed.
theorem rawSeam (h W : G) {x y z : G} (hc : closed x y z) (hw : z * W = W * z) :
    let p := x * y * z
    base h ((sq x)⁻¹ * sq p * (sq y)⁻¹ * sq p * W * z⁻¹ * p) =
      base h ((fifth x)⁻¹ * fifth p) * base (h * p⁻¹) W := by
  let p := x * y * z
  obtain ⟨_, f, g⟩ := (closure (p := p) rfl).mp hc
  have c : W * z⁻¹ = z⁻¹ * W := by
    simpa using congrArg (fun w => z⁻¹ * w * z⁻¹) hw
  change base h ((sq x)⁻¹ * sq p * (sq y)⁻¹ * sq p * W * z⁻¹ * p) =
      base h ((fifth x)⁻¹ * fifth p) * base (h * p⁻¹) W
  rw [assoc _ W z⁻¹, c, g, f]
  simp [second, fifth, sq, base]

#print axioms capStep
#print axioms closure
#print axioms readBack
#print axioms writeBack
#print axioms rawSeam

-- Glue blocks at matching third and first meridians.
inductive Chain : G → List (G × G × G) → Prop
  | nil (x : G) : Chain x []
  | cons {x y z : G} {ts} : closed x y z → Chain z ts → Chain x ((x,y,z) :: ts)

def raw : List (G × G × G) → G
  | [] => 1
  | (x, y, z) :: ts =>
      let p := x * y * z
      (sq x)⁻¹ * sq p * (sq y)⁻¹ * sq p * raw ts * z⁻¹ * p

def factor (x p : G) := (fifth x)⁻¹ * fifth p

theorem fifthComm {x y z : G} (hc : closed x y z) :
    fifth (x * y * z) * x = x * fifth (x * y * z) := by
  let p := x * y * z
  obtain ⟨e, f, g⟩ := (closure (p := p) rfl).mp hc
  have r : third p x = second p (second p x) := by rw [← e, ← f, ← g]
  simpa [p, second, third, sq, fifth] using
    congrArg (fun v => sq p * sq p * v * p) r

theorem localComm {x y z : G} (hc : closed x y z) :
    x * factor x (x * y * z) = factor x (x * y * z) * x := by
  let p := x * y * z
  have q : fifth p * x = x * fifth p := fifthComm hc
  change x * factor x p = factor x p * x
  unfold factor
  rw [assoc _ (fifth p) x, q]
  simp [fifth, sq]

theorem baseComm (h : G) {x w : G} (e : x * w = w * x) :
    base h x * base h w = base h w * base h x := by
  simpa [base] using congrArg (base h) e

theorem chainComm {x : G} {ts} (c : Chain x ts) : x * raw ts = raw ts * x := by
  induction c with
  | nil => simp [raw]
  | @cons x y z ts hc _ ih =>
    let p := x * y * z
    have e : base p⁻¹ z = x := ((closure (p := p) rfl).mp hc).1 ▸ by simp [third, base]
    have v := baseComm p⁻¹ ih
    rw [e] at v
    have step : raw ((x,y,z) :: ts) = factor x p * base p⁻¹ (raw ts) := by
      simpa [base, factor, raw, p] using rawSeam 1 (raw ts) hc ih
    rw [step, ← assoc, localComm hc, assoc, v]
    simp only [p, assoc]

def removeTen (x : G) := (sq (fifth x))⁻¹

def framing (x : G) : Nat → G
  | 0 => 1
  | k+1 => removeTen x * framing x k

def preferred (h : G) : List (G × G × G) → G
  | [] => 1
  | (x, y, z) :: ts =>
      let p := x * y * z
      base h (factor x p) * removeTen (base h x) * preferred (h * p⁻¹) ts

theorem commuteTen {x W : G} (e : x * W = W * x) :
    W * removeTen x = removeTen x * W := by
  have a : W * x⁻¹ = x⁻¹ * W := by
    simpa using congrArg (fun w => x⁻¹ * w * x⁻¹) e
  have b (u : G) : W * (x⁻¹ * u) = x⁻¹ * (W * u) := by rw [← assoc, a, assoc]
  simp only [removeTen, fifth, sq, reverseProduct, assoc, a, b]

-- The left side removes the full writhe at once. The right side removes ten
-- meridians per based factor in the actual order along the chain.
theorem orderedLongitude {x : G} {ts} (c : Chain x ts) (h : G) :
    base h (raw ts) * framing (base h x) ts.length = preferred h ts := by
  induction c generalizing h with
  | nil => simp [base, raw, framing, preferred]
  | @cons x y z ts hc rest ih =>
    let p := x * y * z
    have child := chainComm rest
    have m : base (h * p⁻¹) z = base h x := (readBack h hc).2.2.2.1
    have v := ih (h * p⁻¹)
    rw [m] at v
    have b := baseComm (h * p⁻¹) child
    rw [m] at b
    have a := commuteTen b
    have r : base h (raw ((x,y,z) :: ts)) =
        base h (factor x p) * base (h * p⁻¹) (raw ts) := rawSeam h (raw ts) hc child
    rw [r, List.length_cons, framing, preferred, ← v]
    simp only [assoc]
    rw [← assoc (base (h * p⁻¹) (raw ts)), a, assoc]
    simp only [p, assoc]

#print axioms chainComm
#print axioms orderedLongitude

-- Relate each corrected factor to the explicit spelling in the printer.
theorem printedFactor (h : G) {x y z : G} (hc : closed x y z) :
    let p := x * y * z
    base h (factor x p) * removeTen (base h x) =
      base h (fifth p) * (cube (fifth (base h x)))⁻¹ := by
  let p := x * y * z
  let u := fifth p
  have c : u * x = x * u := fifthComm hc
  have d (v : G) : x * (u * v) = u * (x * v) := by rw [← assoc, ← c, assoc]
  have e : fifth x * u = u * fifth x := by
    simp only [fifth, sq, assoc, ← c, d]
  have f : (fifth x)⁻¹ * u = u * (fifth x)⁻¹ := by
    simpa using congrArg (fun v => (fifth x)⁻¹ * v * (fifth x)⁻¹) e.symm
  change base h ((fifth x)⁻¹ * u) * removeTen (base h x) =
      base h u * (cube (fifth (base h x)))⁻¹
  rw [f]
  simp [removeTen, base, cube, fifth, sq]

#print axioms printedFactor

end BasedPlat
