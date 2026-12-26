import Std

namespace Names

/- A forced projection on a lower execution contributes to the actual upper
   input. The target's signed value there may be arbitrary. -/
theorem contribution {Z W : Type} (le : Z → Z → Prop) (emit : Z → W → Prop)
    (inc : ∀ u v w, le u v → emit u w → emit v w)
    (lower upper : Z) (sub : le lower upper) (ok : W → Prop)
    (accepted : ∃ w, emit lower w ∧ ok w) : ∃ w, emit upper w ∧ ok w := by
  obtain ⟨w, hw, sel⟩ := accepted
  exact ⟨w, inc _ _ _ sub hw, sel⟩

/- Many selections on one high input, accounting for any repeated output.
   The local variable d is the lower bound on distinct values. -/
theorem bound (choices d load : Nat)
    (needed : d*load < choices)
    (count : Nat) (cover : choices ≤ count*load) :
    d < count := by
  apply Classical.byContradiction
  intro ne
  have := Nat.mul_le_mul_right load (Nat.le_of_not_gt ne)
  omega

theorem piece {I J : Type} (small : I → J → Prop)
    (largePiece : ∃ i, ∀ j, ¬ small i j) : ¬ ∀ i, ∃ j, small i j := by
  rintro all
  obtain ⟨i, h⟩ := largePiece
  obtain ⟨j, yes⟩ := all i
  exact h j yes

/- Finite uniform averaging over one law of fillers crossed with one list.
   Each row stores (covered-positive indicator, number of passing negatives). -/
theorem sameLaws (rows : List (Nat × Nat)) (n q : Nat)
    (pair : ∀ row ∈ rows, row.2 + q * row.1 ≤ n) :
    (rows.map Prod.snd).sum + q * (rows.map Prod.fst).sum ≤ rows.length*n := by
  induction rows with
  | nil => simp
  | cons a tail ih =>
    have f := pair a (by simp)
    have h := ih (fun x hx => pair x (List.mem_cons_of_mem a hx))
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.mul_add, Nat.succ_mul]
    omega

theorem unionNames {D : Type} (B I : D → Prop) (incl : ∀ i, B i → I i)
    (idx : D) (inB : B idx) (Y : D → Prop) (no : ¬Y idx) :
    (∀ i, B i → I i) ∧ ¬∀ i, B i → Y i :=
  ⟨incl, fun yes => no (yes idx inB)⟩

#print axioms contribution
#print axioms bound
#print axioms piece
#print axioms sameLaws
#print axioms unionNames
end Names
