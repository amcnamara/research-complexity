import Std

/- Local distribution checks and structural implications used for the
   threshold at four losses. No randomized separator is assumed. -/
namespace FourLoss

def mux (s r a : Bool) := if s then a else r
def productBit (x y r : Bool) := mux x r (xor r y)

def enforced (s r a w : Bool) : Prop :=
  (s = false → w = r) ∧ (s = true → w = a)

theorem mux_exact (s r a w : Bool) :
    enforced s r a w ↔ w = mux s r a := by
  cases s <;> simp [enforced,mux]

theorem bit_correct (x y r : Bool) :
    productBit x y r = xor r (x && y) := by
  cases x <;> cases y <;> cases r <;> rfl

def par (a b c d : Bool) := xor (xor (xor a b) c) d
theorem product_correct (a b c d r s t u : Bool) :
    xor (par r s t u)
      (par (productBit a c r) (productBit a d s)
           (productBit b c t) (productBit b d u)) =
      (xor a b && xor c d) := by
  revert a b c d r s t u
  decide

abbrev Obs := Bool → Bool → Bool → Bool
def draw (f : Obs) (g : Obs) (a b x y r : Bool) :=
  ((f x y r == a) && (g x y r == b)).toNat

def twice (f g : Obs) (a b : Bool) :=
  let d := draw f g a b
  d false false false + d false false true +
  d false true false + d false true true +
  d true false false + d true false true +
  d true true false + d true true true = 2

def X : Obs := fun x _ _ => x
def Y : Obs := fun _ y _ => y
def R : Obs := fun _ _ r => r
def A : Obs := fun _ y r => xor r y
def W : Obs := productBit

/-- The first three pairs cover the control and either branch of the
    multiplexer. The other three are the three pairs of an XOR triple. -/
theorem local_pairs (a b : Bool) :
    twice X R a b ∧ twice X A a b ∧ twice X W a b ∧
    twice Y R a b ∧ twice Y A a b ∧ twice R A a b := by
  revert a b
  unfold twice
  decide

variable {I : Type} (G : I → I → Prop)
def supported (x y z : I) :=
  (G x y ∨ G x z) ∧ (G y x ∨ G y z) ∧ (G z x ∨ G z y)

def retains (u x : I) := ∀ t, G x t → G u t

theorem chooseSlot {x y z : I} (h : supported G x y z) :
    (G x y ∧ (G z x ∨ G z y)) ∨ (G x z ∧ (G y x ∨ G y z)) :=
  h.1.imp (fun a => ⟨a,h.2.2⟩) (fun a => ⟨a,h.2.1⟩)

/-- I consists of address types. A repeated-table type is compatible
    even with itself because distinct variables draw fresh addresses.
    A copy of an Alice type retains its old neighbors. -/
theorem child {x y u v z : I} (symm : ∀ i j, G i j → G j i)
    (h : G x y) (hu : retains G u x) (hv : retains G v y)
    (hz : G z x ∨ G z y) : supported G u v z := by
  have huv := symm _ _ (hv _ (symm _ _ (hu _ h)))
  refine ⟨Or.inl huv,Or.inl (symm _ _ huv),?_⟩
  exact hz.imp (fun a => symm _ _ (hu _ (symm _ _ a)))
    (fun a => symm _ _ (hv _ (symm _ _ a)))

theorem repaired {x y z u v : I} (symm : ∀ i j, G i j → G j i)
    (h : G x y) (hu : retains G u x) (hv : retains G v y)
    (hz : G z x ∨ G z y) :
    supported G u v z ∧ supported G u v y ∧ supported G u v x := by
  exact ⟨child G symm h hu hv hz, child G symm h hu hv (Or.inl (symm _ _ h)),
    child G symm h hu hv (Or.inr h)⟩

def eqCost (a b c d : Bool) :=
  2 * ((a == c).toNat + (a == d).toNat + (b == c).toNat + (b == d).toNat)

theorem four (a b c d : Bool) (mix : a ≠ b ∨ c ≠ d) : eqCost a b c d = 4 := by
  revert a b c d
  decide

/-- Either the newly erased comparison port works, or one of the three
    original violations in the equality group holds. -/
theorem compare (x y z d : Bool) :
    ((x = y) ∧ ¬ (z = true ∧ x = true ∧ y = false)) ∨
    (d = false ∧ x = true ∧ y = false) ∨
    (d = true ∧ x = true ∧ y = false) ∨
    (x = false ∧ y = true) := by
  revert x y z d
  decide

/-- A fixed preimage is enough for a well-defined choice on the image.
    Even if the edited map identifies more points, taking product images
    at nodes keeps every directed terminal valid. -/
theorem descend {B W : Type} (Y : B → W)
    (choice : B → W) (ok : W → W → Prop) (h : ∀ b, ok (Y b) (choice b)) :
    ∃ E : {w // ∃ b, Y b = w} → W, ∀ u, ok u.val (E u) := by
  classical
  let rep (u : {w // ∃ b, Y b = w}) := Classical.choose u.property
  refine ⟨fun u => choice (rep u),fun u => ?_⟩
  have e : Y (rep u) = u.val := Classical.choose_spec u.property
  have step := h (rep u)
  rw [e] at step
  exact step

/-- A family of consistent triples covering all rows contains two distinct
    triples that ask for opposite values on a common variable. -/
theorem opposition {C : Type} (live : C → Prop) (scope : C → Fin 3 → I)
    (bits : C → Fin 3 → Bool)
    (distinct : ∀ c i j, scope c i = scope c j → i = j)
    (covers : ∀ a : I → Bool, ∃ c, live c ∧ ∀ k, a (scope c k) = bits c k) :
    ∃ c d, c ≠ d ∧ live c ∧ live d ∧
      ∃ i j, scope c i = scope d j ∧ bits c i ≠ bits d j := by
  classical
  let yes (x : I) := ∃ d j, live d ∧ scope d j = x ∧ bits d j = true
  obtain ⟨c,hc,h⟩ := covers (fun x => if yes x then false else true)
  specialize h 0
  by_cases pos : yes (scope c 0)
  · rw [if_pos pos] at h
    obtain ⟨d,j,hd,he,hb⟩ := pos
    have neq : bits c 0 ≠ bits d j := by rw [← h,hb]; decide
    refine ⟨c,d,?_,hc,hd,0,j,he.symm,neq⟩
    intro e
    subst d
    exact neq (congrArg (bits c) (distinct c 0 j he.symm))
  · rw [if_neg pos] at h
    exact False.elim (pos ⟨c,0,hc,rfl,h.symm⟩)

#print axioms opposition
#print axioms mux_exact
#print axioms bit_correct
#print axioms product_correct
#print axioms local_pairs
#print axioms chooseSlot
#print axioms repaired
#print axioms four
#print axioms compare
#print axioms descend
end FourLoss
