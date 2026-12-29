import Std

namespace EndpointProjection

variable {α : Type} [DecidableEq α]

def hit (a x : α) : Int := if x = a then 1 else 0
def total (xs : List α) (g : α → Int) := (xs.map g).sum

theorem count (xs : List α) (a : α) (nodup : xs.Nodup) :
    total xs (hit a) = if a ∈ xs then 1 else 0 := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have h := List.nodup_cons.mp nodup
    have tail := ih h.2
    rw [show total (x :: xs) (hit a) = hit a x + total xs (hit a) by simp [total], tail]
    by_cases e : x = a
    · subst x
      simp [hit, h.1]
    · simp [hit, e, Ne.symm e]

theorem linear (xs : List α) (p q r : Int) (a b e : α) :
    total xs (fun x => p*hit a x - q*hit b x + r*hit e x) =
    p*total xs (hit a) - q*total xs (hit b) + r*total xs (hit e) := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    unfold total at *
    simp only [List.map_cons, List.sum_cons, Int.mul_add, ih]
    omega

-- Fix the retained bits. The two compositions no longer depend on
-- the dropped bits x. Their prescribed dropped parts are a,b.
-- p and q indicate consistency on the retained bits alone.
-- r tests that the retained bits are zero, e is the zero completion.
theorem drop_unused (xs : List α) (p q r : Int) (a b e : α)
    (nodup : xs.Nodup) (ha : a ∈ xs) (hb : b ∈ xs) (he : e ∈ xs)
    (source : ∀ x, r*hit e x ≠ 0 →
      p*hit a x - q*hit b x = -1 ∧ r*hit e x = 1) :
    total xs (fun x => if r*hit e x = 0 then p*hit a x - q*hit b x else 0)
      = p - q + r := by
  have restore : (fun x => if r*hit e x = 0 then p*hit a x - q*hit b x else 0)
      = (fun x => p*hit a x - q*hit b x + r*hit e x) := by
    funext x
    by_cases skip : r*hit e x = 0
    · simp [skip]
    · rw [if_neg skip, (source x skip).1, (source x skip).2]
      decide
  rw [restore, linear, count xs a nodup, count xs b nodup, count xs e nodup]
  simp [ha, hb, he]

-- Charging fields that add at least s+1 new variables.
theorem mark {j s L tail : Nat} (adds : j*(s+1) ≤ L)
    (loss : L ≤ j*s + tail) : L ≤ (s+1)*tail := by
  rw [Nat.mul_succ] at adds
  have h := Nat.mul_le_mul_right s (show j ≤ tail by omega)
  rw [Nat.succ_mul, Nat.mul_comm s tail]
  omega

-- q parity answers, o odd classes. At most h odd classes changed.
-- Even groups force half wrong, odd groups force half (rounded down)
-- plus a further error in every unchanged group.
theorem physical {q o h err d forward back : Nat}
    (budget : q+o ≤ 2*err + 2*h) (changed : h ≤ o)
    (dist : h ≤ d) (rows : d ≤ forward) (cap : d ≤ 3*back) :
    q ≤ 2*err + d ∧ (o=q → q ≤ err + forward ∧ q ≤ err + 3*back) := by
  omega

#print axioms drop_unused
#print axioms mark
#print axioms physical
end EndpointProjection
