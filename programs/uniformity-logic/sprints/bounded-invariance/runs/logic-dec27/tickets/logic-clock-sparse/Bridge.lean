import Std

namespace OrderedBridge

/- A successful path has no nonempty return, even off the path. -/
variable {S X Y : Type} (edge : S → S → Prop)

inductive Walk : S → S → Prop
  | refl (u : S) : Walk u u
  | step {u v w : S} : edge u v → Walk v w → Walk u w

theorem join {u v w : S} (left : Walk edge u v) (right : Walk edge v w) :
    Walk edge u w := by
  induction left with
  | refl => exact right
  | step h _ ih => exact .step h (ih right)

structure Ordered (n : Nat) (src dst : Fin n → S) where
  later : ∀ i j, i < j → Walk edge (dst i) (src j)
  noReturn : ∀ i s, edge (src i) s → ¬ Walk edge s (src i)

variable {n : Nat} {src dst : Fin n → S}
variable (R : X → Y → Prop) (x : Fin n → X) (y : Fin n → Y)

theorem triangular (h : Ordered edge n src dst)
    (bridge : ∀ i j, R (x i) (y j) → ∃ t, edge (src i) t ∧ Walk edge t (dst j))
    (i j : Fin n) (early : i < j) : ¬ R (x j) (y i) := by
  intro e
  obtain ⟨t, first, tail⟩ := bridge j i e
  exact h.noReturn j t first (join edge tail (h.later i j early))

/-- A rectangular label can be assigned to at most one diagonal. -/
theorem distinct {C : Type} (label : Fin n → C)
    (tri : ∀ i j, i < j → ¬ R (x j) (y i))
    (mix : ∀ i j, label i = label j → R (x i) (y j)) :
    ∀ i j, label i = label j → i = j := by
  intro i j e
  rcases Nat.lt_trichotomy i.val j.val with h|h|h
  · exact False.elim (tri i j h (mix j i e.symm))
  · exact Fin.ext h
  · exact False.elim (tri j i h (mix i j e))

/-- The diagonal forces linear independence by elimination in order.
    A column sum over the chosen integer coefficients is zero. -/
def colSum (a : Nat → Nat → Int) (c : Nat → Int) (j m : Nat) :=
  ((List.range m).map (fun i => c i * a i j)).sum

private theorem snoc (xs : List Int) (z : Int) :
    (xs ++ [z]).sum = xs.sum + z := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp [ih, Int.add_assoc]

theorem full (a : Nat → Nat → Int) (c : Nat → Int)
    (d : ∀ i, i < n → a i i = 1)
    (z : ∀ i j, j < i → i < n → a i j = 0)
    (rel : ∀ j, j < n → colSum a c j n = 0) :
    ∀ j, j < n → c j = 0 := by
  intro j
  induction j using Nat.strongRecOn with
  | ind j ih =>
    intro hj
    have h : ∀ m, m ≤ n → colSum a c j m = if j < m then c j else 0 := by
      intro m
      induction m with
      | zero => simp [colSum]
      | succ m hm =>
        intro le
        have eq : colSum a c j (m+1) = colSum a c j m + c m * a m j := by
          simp [colSum, List.range_succ, snoc]
        rw [eq, hm (by omega)]
        rcases Nat.lt_trichotomy m j with e|e|e
        · rw [ih m e (by omega)]
          simp [show ¬ j < m+1 by omega, show ¬ j < m by omega]
        · subst m
          simp [d j hj]
        · rw [z m j e le]
          simp [e, show j < m+1 by omega]
    simpa [rel j hj, hj] using (h n (Nat.le_refl _)).symm

#print axioms triangular
#print axioms distinct
#print axioms full
end OrderedBridge
