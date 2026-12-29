import Std

/- Net signed counts in one half. The first list is the queried window,
   the second is the rest of the half. The sign condition is imposed on
   boxes, allowing both signs among individual faces of one box. -/
namespace BoxFlux

def total : List Int → Int
  | [] => 0
  | z :: rest => z + total rest

def consistent (zs : List Int) : Prop :=
  (∀ z ∈ zs, 0 ≤ z) ∨ (∀ z ∈ zs, z ≤ 0)

def charged (zs : List Int) : Prop := ∃ z ∈ zs, z ≠ 0

def correctBit (side : Bool) (z : Int) : Bool :=
  if side then decide (0 < z) else decide (z < 0)

theorem split_sum (xs ys : List Int) :
    total (xs ++ ys) = total xs + total ys := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total, ih, Int.add_assoc]

private theorem nonneg {xs : List Int} (h : ∀ z ∈ xs, 0 ≤ z) :
    0 ≤ total xs ∧ (charged xs → 0 < total xs) := by
  induction xs with
  | nil => simp [total, charged]
  | cons x xs ih =>
    have hx := h x (by simp)
    obtain ⟨a, b⟩ := ih (fun i hi => h i (List.mem_cons_of_mem _ hi))
    rw [total]
    refine ⟨by omega, ?_⟩
    rintro ⟨z, hz, ne⟩
    rcases List.mem_cons.mp hz with rfl | hm
    · omega
    · have := b ⟨z, hm, ne⟩
      omega

private theorem nonpos {xs : List Int} (h : ∀ z ∈ xs, z ≤ 0) :
    total xs ≤ 0 ∧ (charged xs → total xs < 0) := by
  induction xs with
  | nil => simp [total, charged]
  | cons x xs ih =>
    have hx := h x (by simp)
    obtain ⟨a, b⟩ := ih (fun i hi => h i (List.mem_cons_of_mem _ hi))
    rw [total]
    refine ⟨by omega, ?_⟩
    rintro ⟨z, hz, ne⟩
    rcases List.mem_cons.mp hz with rfl | hm
    · omega
    · have := b ⟨z, hm, ne⟩
      omega

theorem charged_window (xs ys : List Int) (h : consistent (xs ++ ys))
    (hc : charged xs) :
    (0 < total xs ∧ 0 < total (xs ++ ys)) ∨
    (total xs < 0 ∧ total (xs ++ ys) < 0) := by
  have hx : charged (xs ++ ys) := by
    obtain ⟨z, hz, ne⟩ := hc
    exact ⟨z, List.mem_append.mpr (.inl hz), ne⟩
  rcases h with hp | hn
  · exact .inl ⟨(nonneg (fun z hz => hp z (List.mem_append.mpr (.inl hz)))).2 hc,
      (nonneg hp).2 hx⟩
  · exact .inr ⟨(nonpos (fun z hz => hn z (List.mem_append.mpr (.inl hz)))).2 hc,
      (nonpos hn).2 hx⟩

/-- Integer conservation, with the right signed count d and total flux one. -/
theorem recover (side : Bool) (d : Int) (xs ys : List Int)
    (h : consistent (xs ++ ys)) (hc : charged xs)
    (law : total (xs ++ ys) = if side then d else 1-d) :
    total xs ≠ 0 ∧ correctBit side (total xs) = decide (0 < d) := by
  have sign := charged_window xs ys h hc
  cases side <;> simp only [correctBit, Bool.false_eq_true, if_false, if_true,
    decide_eq_decide] at * <;> omega

theorem neutral_insert (before after : List Int) (u : Int) :
    total (before ++ u :: (-u) :: after) = total (before ++ after) := by
  rw [split_sum, split_sum, total, total]
  omega

#print axioms charged_window
#print axioms recover
#print axioms neutral_insert

end BoxFlux
