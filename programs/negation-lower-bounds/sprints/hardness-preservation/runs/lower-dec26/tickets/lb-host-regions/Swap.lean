import Std

namespace Region.Swap

/-- The upper and lower bounds with an integer denominator for 1-g.
    If no clause fails, g vanishes. -/
theorem envelope (fail : Nat) (den h : Int) (zero : fail = 0 → h = den) :
    (1 - (fail : Int)) * (h*h) ≤ (if fail = 0 then den*den else 0) ∧
    (if fail = 0 then den*den else 0) ≤ h*h := by
  by_cases hf : fail = 0
  · simp [zero hf, hf]
  · simp only [if_neg hf]
    have le : 1 - (fail : Int) ≤ 0 := by omega
    have sq : 0 ≤ h*h := by
      by_cases hs : 0 ≤ h
      · exact Int.mul_nonneg hs hs
      · have hh : 0 ≤ -h := by omega
        simpa only [Int.neg_mul, Int.mul_neg, Int.neg_neg] using Int.mul_nonneg hh hh
    constructor
    · have z := Int.mul_nonneg (Int.neg_nonneg_of_nonpos le) sq
      rw [Int.neg_mul] at z
      omega
    · exact sq

variable {I X : Type}
def total (f : X → Nat) : List X → Nat
  | [] => 0
  | x :: xs => f x + total f xs

theorem sumExchange (f : X → I → Nat) (xs : List X) (is : List I) :
    total (fun x => total (f x) is) xs =
    total (fun i => total (fun x => f x i) xs) is := by
  induction xs with
  | nil =>
    simp only [total]
    induction is with
    | nil => rfl
    | cons i is ih => rw [total, Nat.zero_add]; exact ih
  | cons x xs ih =>
    simp only [total, ih]
    clear ih
    induction is with
    | nil => rfl
    | cons i is ih => simp only [total]; omega

/-- Worlds include the auxiliary symbols. The index list may contain
    illegal swaps, assigned zero on both sides. Only a marginal bound
    per swap is needed. -/
theorem transfer (actual ghost bad : X → Nat) (shifted : X → I → Nat)
    (xs : List X) (is : List I) (err : Nat)
    (change : total actual xs ≤ total ghost xs + err)
    (exchange : ∀ x, ghost x ≤ bad x + total (shifted x) is)
    (rejected : ∀ i ∈ is, total (fun x => shifted x i) xs ≤ err) :
    total actual xs ≤ total bad xs + (is.length + 1)*err := by
  have cover : total ghost xs ≤ total bad xs +
      total (fun x => total (shifted x) is) xs := by
    clear change rejected
    induction xs with
    | nil => simp [total]
    | cons x xs ih =>
      have := exchange x
      simp only [total]
      omega
  rw [sumExchange] at cover
  have bound : total (fun i => total (fun x => shifted x i) xs) is ≤
      is.length * err := by
    clear change cover exchange
    induction is with
    | nil => simp [total]
    | cons i is ih =>
      obtain ⟨a,b⟩ := List.forall_mem_cons.mp rejected
      rw [total, List.length_cons, Nat.succ_mul]
      have := ih b
      omega
  rw [Nat.succ_mul]
  omega

#print axioms envelope
#print axioms sumExchange
#print axioms transfer
end Region.Swap
