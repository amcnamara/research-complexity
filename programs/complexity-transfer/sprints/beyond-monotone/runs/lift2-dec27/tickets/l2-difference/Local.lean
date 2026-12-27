import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Basic

/-! Local normalization for one nonlinear difference. The global row type X
can contain extra coordinates outside I. The single-table edit law follows
by the forest argument in normalization.md. -/

namespace Difference

abbrev Tables (I A : Type*) := I → A → Bool

def flat {I A : Type*} (p : I → Bool) : Tables I A := fun i _ => p i

def offset (c s d v : Bool) : Bool := (s && d) ^^ ((s ^^ c) && v)

private theorem samePattern : ∀ c s t d v : Bool,
    (s = t ∨ d = v) → offset c s d v = offset c t d v := by decide

private theorem transfer : ∀ c s t d e v w : Bool,
    (s = t ∨ d = e) →
    offset c s d v = offset c t d w → offset c s e v = offset c t e w := by decide

private theorem onBase : ∀ c d v w : Bool, offset c c d v = offset c c d w := by decide

private theorem recover : ∀ c s d v : Bool,
    (offset c s d v ^^ (s && d)) = ((s ^^ c) && v) := by decide

/-- The edit law is needed only when the words agree, or the two rows can
be extended together off I. The 'far' predicate describes compatibility
of their exterior addresses. -/
structure Model (I A X : Type*) where
  addr : X → I → A
  s : X → Bool
  L : Tables I A → Bool
  ok : (I → Bool) → Prop
  far : X → X → Prop
  extendRows : ∀ x y, ∃ a b, addr a = addr x ∧ addr b = addr y ∧ far a b
  spare : ∀ x y, ∃ z, (∀ i, addr z i ≠ addr x i) ∧ (∀ i, addr z i ≠ addr y i)
  edit : ∀ (x y : X) (U V : Tables I A) (p q : I → Bool),
    ok p → ok q → (p = q ∨ far x y) →
    (∀ i, U i (addr x i) = p i) → (∀ i, U i (addr y i) = q i) →
    (∀ i, V i (addr x i) = p i) → (∀ i, V i (addr y i) = q i) →
    (∃ i, ∀ j, j ≠ i → U j = V j) → s x = s y ∨ L U = L V

namespace Model
variable {I A X : Type*} (F : Model I A X)

def reads (x : X) (U : Tables I A) (p : I → Bool) := ∀ i, U i (F.addr x i) = p i

def val (c : Bool) (x : X) (U : Tables I A) (p : I → Bool) :=
  offset c (F.s x) (F.L U) (F.L (flat p))

variable [Fintype I]

theorem stable {x y : X} {p q : I → Bool} {U V : Tables I A}
    (hp : F.ok p) (hq : F.ok q) (pair : p = q ∨ F.far x y)
    (ux : F.reads x U p) (uy : F.reads y U q)
    (vx : F.reads x V p) (vy : F.reads y V q) :
    F.s x = F.s y ∨ F.L U = F.L V := by
  classical
  by_cases eq : F.s x = F.s y
  · exact Or.inl eq
  right
  suffices aux : ∀ t : Finset I, ∀ T : Tables I A, F.reads x T p → F.reads y T q →
      (∀ i, i ∉ t → T i = V i) → F.L T = F.L V by
    exact aux Finset.univ U ux uy (by simp)
  intro t
  induction t using Finset.induction_on with
  | empty =>
    intro T _ _ agree
    exact congrArg F.L (funext fun i => agree i (by simp))
  | @insert i t _ ih =>
    intro T tx ty agree
    let R : Tables I A := fun j => if j = i then V j else T j
    have rx : F.reads x R p := by
      intro j
      by_cases h : j = i
      · simpa [R,h] using vx j
      · simpa [R,h] using tx j
    have ry : F.reads y R q := by
      intro j
      by_cases h : j = i
      · simpa [R,h] using vy j
      · simpa [R,h] using ty j
    have same := (F.edit x y T R p q hp hq pair tx ty rx ry
      ⟨i,fun j h => by simp [R,h]⟩).resolve_left eq
    refine same.trans (ih R rx ry ?_)
    intro j hj
    by_cases h : j = i
    · simp [R,h]
    · simpa [R,h] using agree j (by simp [h,hj])

theorem same {x y : X} {p : I → Bool} {U : Tables I A} (c : Bool)
    (hp : F.ok p) (hx : F.reads x U p) (hy : F.reads y U p) :
    F.val c x U p = F.val c y U p :=
  samePattern _ _ _ _ _ (F.stable (V := flat p) hp hp (Or.inl rfl)
    hx hy (fun _ => rfl) (fun _ => rfl))

/-- Transport equality while keeping both reads, even for a pair whose
exterior addresses originally overlapped. -/
theorem move {x y : X} {p q : I → Bool} {U V : Tables I A} {c : Bool}
    (hp : F.ok p) (hq : F.ok q)
    (ux : F.reads x U p) (uy : F.reads y U q)
    (vx : F.reads x V p) (vy : F.reads y V q)
    (eq : F.val c x U p = F.val c y U q) :
    F.val c x V p = F.val c y V q := by
  obtain ⟨a,b,ha,hb,far⟩ := F.extendRows x y
  have ua : F.reads a U p := by simpa [reads,ha] using ux
  have ub : F.reads b U q := by simpa [reads,hb] using uy
  have va : F.reads a V p := by simpa [reads,ha] using vx
  have vb : F.reads b V q := by simpa [reads,hb] using vy
  rw [F.same c hp ux ua, F.same c hq uy ub] at eq
  rw [F.same c hp vx va, F.same c hq vy vb]
  exact transfer _ _ _ _ _ _ _ (F.stable hp hq (Or.inr far) ua ub va vb) eq
/-- Two everywhere-disagreeing address rows with the same selector c are
available by pigeonholing three constant rows. A third row avoids two
prescribed rows coordinatewise. These suffice for witness independence. -/
theorem consistent {a b x y : X} {c : Bool} {p q : I → Bool} {T : Tables I A}
    (ab : ∀ i, F.addr a i ≠ F.addr b i) (sa : F.s a = c) (sb : F.s b = c)
    (hp : F.ok p) (hq : F.ok q) (tx : F.reads x T p) (ty : F.reads y T q) :
    F.val c x T p = F.val c y T q := by
  classical
  obtain ⟨z, zy, zb⟩ := F.spare y b
  let U : Tables I A := fun i j => if j = F.addr y i then q i else p i
  let V : Tables I A := fun i j => if j = F.addr z i then p i else q i
  let W : Tables I A := fun i j => if j = F.addr b i then q i else p i
  have ux : F.reads x U p := by
    intro i
    by_cases h : F.addr x i = F.addr y i
    · have pq := tx i
      rw [h, ty i] at pq
      simpa [U,h] using pq
    · simp [U,h]
  have uy : F.reads y U q := fun i => by simp [U]
  have uz : F.reads z U p := fun i => by simp [U,zy i]
  have vz : F.reads z V p := fun i => by simp [V]
  have vy : F.reads y V q := fun i => by simp [V,Ne.symm (zy i)]
  have vb : F.reads b V q := fun i => by simp [V,Ne.symm (zb i)]
  have wa : F.reads a W p := fun i => by simp [W,ab i]
  have wb : F.reads b W q := fun i => by simp [W]
  have wz : F.reads z W p := fun i => by simp [W,zb i]
  apply F.move hp hq ux uy tx ty
  rw [F.same c hp ux uz]
  apply F.move hp hq vz vy uz uy
  rw [F.same c hq vy vb]
  apply F.move hp hq wz wb vz vb
  rw [F.same c hp wz wa]
  unfold val
  rw [sa,sb]
  exact onBase _ _ _ _

/-- One bit depending only on the local tables works simultaneously for
every global row whose local pattern is admissible. The difference L stays
unchanged. -/
theorem localEntry {a b : X} {c : Bool}
    (ab : ∀ i, F.addr a i ≠ F.addr b i) (sa : F.s a = c) (sb : F.s b = c) :
    ∃ B : Tables I A → Bool, ∀ (x : X) (T : Tables I A) (p : I → Bool),
      F.ok p → F.reads x T p →
      (B T ^^ (F.s x && F.L T)) = ((F.s x ^^ c) && F.L (flat p)) := by
  classical
  let R (T : Tables I A) := ∃ (x : X) (p : I → Bool),
    F.ok p ∧ F.reads x T p ∧ F.val c x T p = true
  refine ⟨fun T => decide (R T), ?_⟩
  intro x T p hp tx
  have iff : R T ↔ F.val c x T p = true := by
    constructor
    · rintro ⟨y,q,hq,ty,h⟩
      exact (F.consistent ab sa sb hp hq tx ty).trans h
    · exact fun h => ⟨x,p,hp,tx,h⟩
  have valEq : decide (R T) = F.val c x T p := by
    cases h : F.val c x T p <;> simp [iff,h]
  change (decide (R T) ^^ (F.s x && F.L T)) = _
  rw [valEq]
  exact recover _ _ _ _

#print axioms stable
#print axioms consistent
#print axioms localEntry
end Model
end Difference
