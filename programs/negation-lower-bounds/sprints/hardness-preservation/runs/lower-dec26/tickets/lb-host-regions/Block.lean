import Std

namespace Region.Parity

/-- Degree-by-degree counts, with nonnegative weights in descending order. -/
inductive Profile where
  | endP
  | step (a b weight : Nat) (tail : Profile)

open Profile
def left : Profile → Nat
  | endP => 0
  | step a _ w tail => a*w + left tail
def right : Profile → Nat
  | endP => 0
  | step _ b w tail => b*w + right tail

/-- The surplus counts how many more comparison monomials than actual
    points there were up to the preceding degree. -/
def dominates : Profile → Nat → Nat → Prop
  | endP, _, _ => True
  | step a b w tail, surplus, last =>
    w ≤ last ∧ a ≤ b + surplus ∧ dominates tail (b + surplus - a) w

theorem abel (p : Profile) (surplus last : Nat) (h : dominates p surplus last) :
    left p ≤ right p + surplus*last := by
  induction p generalizing surplus last with
  | endP => simp [left]
  | step a b w tail ih =>
    obtain ⟨le,fit,more⟩ := h
    have remain := ih _ _ more
    have cap := Nat.mul_le_mul_left surplus le
    have eq : (b + surplus - a)*w + a*w = b*w + surplus*w := by
      rw [← Nat.add_mul, Nat.sub_add_cancel fit, Nat.add_mul]
    simp only [left,right]
    omega

/- A list of distinct representatives gives an injection into the
    enlarged uniform fiber. -/
variable {A : Type}
def hits (ok : A → Bool) : List A → Nat
  | [] => 0
  | x :: xs => (if ok x then 1 else 0) + hits ok xs

theorem remove [DecidableEq A] (ok : A → Bool) (x : A) (ys : List A)
    (mem : x ∈ ys) :
    hits ok ys = (if ok x then 1 else 0) + hits ok (ys.erase x) := by
  induction ys with
  | nil => contradiction
  | cons y ys ih =>
    by_cases h : y = x
    · subst y
      simp [hits]
    · have hm := (List.mem_cons.mp mem).resolve_left (Ne.symm h)
      rw [List.erase_cons_tail (by simp [h])]
      simp only [hits]
      have eq := ih hm
      omega

theorem lift [DecidableEq A] (ok : A → Bool) (small large : List A)
    (nd : small.Nodup) (inc : ∀ x ∈ small, x ∈ large) :
    hits ok small ≤ hits ok large := by
  induction small generalizing large with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    obtain ⟨out,distinct⟩ := List.nodup_cons.mp nd
    rw [remove ok x large (inc x (by simp)),hits]
    apply Nat.add_le_add_left
    apply ih _ distinct
    intro y hy
    have ne : y ≠ x := fun eq => out (eq ▸ hy)
    exact (List.mem_erase_of_ne ne).mpr (inc y (by simp [hy]))

/-- A block spanning the residual subspace must give this many fresh
    tests unless the span deficiency has already fallen below threshold.
    A test is charged either to a missed column or to a rank increase. -/
inductive Scan (delta : Nat) : Nat → Nat → Prop
  | start : Scan delta 0 0
  | step {d t extra : Nat} : Scan delta d t → delta ≤ extra →
      Scan delta (d+1) (t+extra)

theorem charge {delta d t : Nat} (h : Scan delta d t) : d * delta ≤ t := by
  induction h with
  | start => simp
  | step _ enough ih =>
    rw [Nat.succ_mul]
    omega

#print axioms abel
#print axioms lift
#print axioms charge
end Region.Parity
