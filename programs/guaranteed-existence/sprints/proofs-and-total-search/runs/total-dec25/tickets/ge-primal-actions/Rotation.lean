import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Linarith

namespace MovingHoles

/-- t = ceiling((m-n)/k). There are t+1 layers. -/
theorem capacity {m n k t : ℕ} (h : 2*k ≤ n) (lo : 0 < t)
    (least : (t-1)*k < m-n) (enough : m-n ≤ t*k) :
    (t+1)*k ≤ m ∧ m-(t+1)*k ≤ n-k := by
  have p : t*k = (t-1)*k + k := by
    conv => lhs; rw [← Nat.sub_add_cancel (show 1 ≤ t from lo), Nat.add_mul, one_mul]
  rw [Nat.add_mul, one_mul]
  omega

variable {R H : Type*}

/-- w r x y says that the positive cell in layer r, position x and
hole y is fixed by the term. Activation on the board forces y=x. -/
theorem fullLayer [AddGroup H] (w : R → H → H → Prop)
    (move : ∀ r x y a, w r x y → w r (a+x) (a+y))
    (active : ∀ r x y, w r x y → x = y)
    {r : R} {x y : H} (one : w r x y) :
    ∀ i j, w r i j ↔ i = j := by
  have e := active r x y one
  subst y
  intro i j
  refine ⟨active r i j, ?_⟩
  rintro rfl
  simpa only [sub_add_cancel] using move r x x (i-x) one

/-- Even independently reassigning the k holes in just two named
layers gives (k!)² images. -/
theorem twoLayers (f g u v : Equiv.Perm H)
    (same : ∀ (b : Bool) (i j : H),
      (if b then f i = j else g i = j) ↔ (if b then u i = j else v i = j)) :
    f = u ∧ g = v := by
  constructor
  · apply Equiv.ext
    intro i
    simpa using (same true i (u i)).mpr (by simp)
  · apply Equiv.ext
    intro i
    simpa using (same false i (v i)).mpr (by simp)

/-- Independent rotations give an entire positive rectangle. -/
theorem rectangle [AddGroup H] (w : R → H → Prop) [AddGroup R]
    (move : ∀ x y a b, w x y → w (a+x) (b+y))
    {x : R} {y : H} (one : w x y) :
    ∀ i j, w i j := by
  intro i j
  simpa only [sub_add_cancel] using move x y (i-x) (j-y) one

#print axioms capacity
#print axioms fullLayer
#print axioms twoLayers
#print axioms rectangle
end MovingHoles
