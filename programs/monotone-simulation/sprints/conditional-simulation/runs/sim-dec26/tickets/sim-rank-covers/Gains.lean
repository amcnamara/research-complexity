import Std

/-! A matching of lost occurrences into gains, over abstract nonnegative values. -/
namespace FeatureGain

variable {V : Type} [Add V] [Zero V]
variable (exchange : ∀ a b c : V, a + (b + c) = b + (a + c))
include exchange in
theorem permSum (a b : List V) (p : a.Perm b) : a.sum = b.sum := by
  induction p with
  | nil => rfl
  | cons x _ ih => simp only [List.sum_cons, ih]
  | swap x y a => simp only [List.sum_cons]; apply exchange
  | trans _ _ ih hk => exact ih.trans hk

variable {I : Type} [DecidableEq I] [LE V]
variable (nonneg : ∀ a : V, 0 ≤ a)
variable (mono : ∀ a b c d : V, a ≤ b → c ≤ d → a + c ≤ b + d)
include exchange nonneg mono in
theorem matched (w : I → V) (f : I → I) (loss gain : List I)
    (higher : ∀ e ∈ loss, w e ≤ w (f e))
    (inside : ∀ e ∈ loss, f e ∈ gain)
    (distinct : (loss.map f).Nodup) :
    (loss.map w).sum ≤ (gain.map w).sum := by
  induction loss generalizing gain with
  | nil => exact nonneg _
  | cons a l ih =>
    simp only [List.map_cons, List.nodup_cons] at distinct
    have ag := inside a (by simp)
    have ht : ∀ e ∈ l, w e ≤ w (f e) :=
      fun e h => higher e (List.mem_cons_of_mem a h)
    have it : ∀ e ∈ l, f e ∈ gain.erase (f a) := by
      intro e he
      have ne : f e ≠ f a := fun h => distinct.1 (List.mem_map.mpr ⟨e, he, h⟩)
      exact (List.mem_erase_of_ne ne).mpr (inside e (List.mem_cons_of_mem a he))
    rw [permSum exchange _ _ ((List.perm_cons_erase ag).map w)]
    simp only [List.map_cons, List.sum_cons]
    exact mono _ _ _ _ (higher a (by simp)) (ih _ ht it distinct.2)

#print axioms permSum
#print axioms matched
end FeatureGain
