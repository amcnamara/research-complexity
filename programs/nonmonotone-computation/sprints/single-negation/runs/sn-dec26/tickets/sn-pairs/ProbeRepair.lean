import Std

/-!
The point test takes positive and negative literals separately. Its negative
inputs are replaced by shared positive recursive calls. Only the semantics
are formalized here. Circuit counts, prime decompositions and the concrete
source examples are in the accompanying argument.
-/

namespace ProbeRepair

abbrev Word (ι : Type) := ι → Prop
def Sub {ι : Type} (x y : Word ι) := ∀ i, x i → y i
def erase {ι : Type} (x : Word ι) (i : ι) : Word ι := fun j => x j ∧ j ≠ i
def neg {ι : Type} (x : Word ι) : Word ι := fun i => ¬ x i

variable {ι : Type} (V : Word ι → Word ι → Prop)
  (pos : ∀ {x x' y y'}, Sub x x' → Sub y y' → V x y → V x' y')
  (wt : Word ι → Nat)
  (mono : ∀ {x y}, Sub x y → wt x ≤ wt y)
  (drop : ∀ (x : Word ι) (i : ι), x i → wt (erase x i) < wt x)
  (r : Nat)

def repair : Nat → Word ι → Prop
  | 0, x => r ≤ wt x
  | h+1, x => V x (fun i => repair h (erase x i))

include pos mono in
theorem increasing (h : Nat) {x y : Word ι} (xy : Sub x y) :
    repair V wt r h x → repair V wt r h y := by
  induction h generalizing x y with
  | zero => exact fun hx => Nat.le_trans hx (mono xy)
  | succ h ih =>
    simp only [repair]
    apply pos xy
    intro i
    apply ih
    exact fun j hj => ⟨xy j hj.1, hj.2⟩

include pos in
theorem point (x : Word ι) (large : r ≤ wt x) (yes : V x (neg x)) (h : Nat) :
    repair V wt r h x := by
  induction h with
  | zero => exact large
  | succ h ih =>
    rw [repair]
    refine pos (fun _ hx => hx) ?_ yes
    intro i hi
    have he : erase x i = x := by
      funext j
      apply propext
      exact ⟨And.left, fun hj => ⟨hj, fun e => hi (e ▸ hj)⟩⟩
    exact he.symm ▸ ih

include pos drop in
theorem reject (h : Nat) (y : Word ι) (small : wt y < r + h)
    (no : ∀ z, Sub z y → ¬ V z (neg z)) : ¬ repair V wt r h y := by
  induction h generalizing y with
  | zero =>
    simp only [Nat.add_zero] at small
    exact Nat.not_le_of_lt small
  | succ h ih =>
    intro accepted
    apply no y (fun _ h' => h')
    rw [repair] at accepted
    refine pos (fun _ hy => hy) ?_ accepted
    intro i hi yi
    have he := drop y i yi
    apply ih (erase y i) (by omega) _ hi
    exact fun z hz => no z (fun j hj => (hz j hj).1)

-- The mask of active positions takes an existential union separately
-- at each child. Enabled sets do not need to be related to each other.
def active {P I : Type} (a : P → Prop) (u : P → Word I) : Word I :=
  fun i => ∃ p, a p ∧ u p i

-- A positive slice at an individual proof is witnessed by one probe
-- whose whole column is in the slice. The two probes need not form
-- a rectangle contained in R.
theorem splice {P Q I J : Type} (u : P → Word I) (v : Q → Word J)
    (R : P → Q → Prop)
    (left : ∀ p q, R p q → ∃ i, u p i ∧ ∀ p', u p' i → R p' q)
    (right : ∀ p q, R p q → ∃ j, v q j ∧ ∀ q', v q' j → R p q')
    (a : P → Prop) (b : Q → Prop)
    (p : P) (q : Q) (hit : R p q)
    (le : Sub (u p) (active a u)) (re : Sub (v q) (active b v)) :
    ∃ p' q', a p' ∧ b q' ∧ R p' q' := by
  obtain ⟨i, hi, li⟩ := left p q hit
  obtain ⟨p', hp', ui⟩ := le i hi
  obtain ⟨j, hj, rj⟩ := right p' q (li p' ui)
  obtain ⟨q', hq', vj⟩ := re j hj
  exact ⟨p', q', hp', hq', rj q' vj⟩

#print axioms increasing
#print axioms point
#print axioms reject
#print axioms splice

end ProbeRepair
