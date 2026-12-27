import Std

/- The two alternatives of the finite table argument in outer-functions.md.
   Use the false and true inputs as the two types. Lists may have repeats. -/
namespace OuterFunctions

variable {α β : Type}

private def tot (w : α → Nat) : List α → Nat
  | [] => 0
  | x :: xs => w x + tot w xs

private theorem tally (xs : List α) (p : α → Bool) (w : α → Nat) :
    tot (fun x => (if p x then 1 else 0) + w x) xs =
      (xs.filter p).length + tot w xs := by
  induction xs with
  | nil => simp [tot]
  | cons x xs ih =>
    cases h : p x <;> simp only [tot, List.filter_cons, h, ih] <;> simp <;> omega

private theorem zero (xs : List α) : tot (fun _ => 0) xs = 0 := by
  induction xs <;> simp_all [tot]

private theorem accounting (r : α → β → Bool) (xs : List α) (ys : List β) :
    tot (fun y => (xs.filter (fun x => r x y)).length) ys +
    tot (fun x => (ys.filter (fun y => !(r x y))).length) xs =
    xs.length * ys.length := by
  induction xs with
  | nil => simp [tot, zero]
  | cons x xs ih =>
    have add : (ys.filter (r x)).length +
        (ys.filter (fun y => !(r x y))).length = ys.length := by
      clear ih
      induction ys with
      | nil => rfl
      | cons y ys h =>
        cases e : r x y <;> simp [List.filter_cons, e] <;> omega
    have step : (fun y => ((x :: xs).filter (fun t => r t y)).length) =
        fun y => (if r x y then 1 else 0) + (xs.filter (fun t => r t y)).length := by
      funext y
      cases e : r x y <;> simp [List.filter_cons, e, Nat.add_comm]
    rw [step, tally, tot, List.length_cons, Nat.succ_mul]
    omega

private theorem heavy (xs : List α) (w : α → Nat) (n : Nat)
    (h : ∀ x ∈ xs, n < 2 * w x) :
    xs.length * (n+1) ≤ 2 * tot w xs := by
  induction xs with
  | nil => simp [tot]
  | cons x xs ih =>
    have a := h x (by simp)
    have b := ih (fun y hy => h y (by simp [hy]))
    rw [List.length_cons, Nat.succ_mul, tot]
    omega

theorem halve (r : α → β → Bool) (xs : List α) (ys : List β)
    (ne : xs ≠ []) :
    (∃ y, 2 * (xs.filter (fun x => r x y)).length ≤ xs.length) ∨
    (∃ x, 2 * (ys.filter (fun y => !(r x y))).length ≤ ys.length) := by
  apply Classical.byContradiction
  intro no
  have c := heavy ys (fun y => (xs.filter (fun x => r x y)).length)
    xs.length (fun y _ => Nat.lt_of_not_ge (fun le => no (.inl ⟨y, le⟩)))
  have b := heavy xs (fun x => (ys.filter (fun y => !(r x y))).length)
    ys.length (fun x _ => Nat.lt_of_not_ge (fun le => no (.inr ⟨x, le⟩)))
  rw [Nat.mul_succ, Nat.mul_comm ys.length xs.length] at c
  rw [Nat.mul_succ] at b
  have pos := List.length_pos_iff.mpr ne
  have a := accounting r xs ys
  omega

theorem covers (r : α → β → Bool) (xs : List α) (ys : List β)
    (m n : Nat) (hx : xs.length < 2^m) (hy : ys.length < 2^n) :
    (∃ s : List β, s.length ≤ m ∧ ∀ x ∈ xs, ∃ y ∈ s, r x y = false) ∨
    (∃ s : List α, s.length ≤ n ∧ ∀ y ∈ ys, ∃ x ∈ s, r x y = true) := by
  by_cases ex : xs = []
  · exact .inl ⟨[], by simp, by simp [ex]⟩
  by_cases ey : ys = []
  · exact .inr ⟨[], by simp, by simp [ey]⟩
  rcases halve r xs ys ex with ⟨y, sm⟩ | ⟨x, sm⟩
  · cases m with
    | zero => have := List.length_pos_iff.mpr ex; rw [Nat.pow_zero] at hx; omega
    | succ m =>
      rw [Nat.pow_succ] at hx
      rcases covers r (xs.filter (fun x => r x y)) ys m n (by omega) hy with
        ⟨s, len, good⟩ | done
      · refine .inl ⟨y :: s, by simp [len], ?_⟩
        intro x mem
        cases e : r x y with
        | false => exact ⟨y, by simp, e⟩
        | true =>
          obtain ⟨z, hz, ok⟩ := good x (List.mem_filter.mpr ⟨mem,e⟩)
          exact ⟨z, by simp [hz], ok⟩
      · exact .inr done
  · cases n with
    | zero => have := List.length_pos_iff.mpr ey; rw [Nat.pow_zero] at hy; omega
    | succ n =>
      rw [Nat.pow_succ] at hy
      rcases covers r xs (ys.filter (fun y => !(r x y))) m n hx (by omega) with
        done | ⟨s, len, good⟩
      · exact .inl done
      · refine .inr ⟨x :: s, by simp [len], ?_⟩
        intro y mem
        cases e : r x y with
        | true => exact ⟨x, by simp, e⟩
        | false =>
          obtain ⟨z, hz, ok⟩ := good y (List.mem_filter.mpr ⟨mem, by simp [e]⟩)
          exact ⟨z, by simp [hz], ok⟩
termination_by m+n
decreasing_by all_goals omega

theorem interval (a b d m low high : Nat)
    (budget : a + b + 1 + d = m) (ordered : low ≤ high)
    (bottomError : a < low) (topError : b < m - high) :
    1 ≤ d ∧ high - low ≤ d-1 := by
  omega

#print axioms covers
#print axioms interval
end OuterFunctions
