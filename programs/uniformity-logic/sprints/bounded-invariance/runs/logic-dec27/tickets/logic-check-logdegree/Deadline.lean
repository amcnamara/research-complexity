import Mathlib.Data.Nat.Log

/-!
The exponent variable in these lemmas is a proof parameter.
The single function L is a bound on the logarithm of charged work.
No rate or map to a successful competing program occurs as input.
-/
namespace Deadline

-- If the true first event is at f, a query that triggers
-- inspection never needs work above f, including deadlines before f.
theorem stopAtFirst (P : Nat → Prop) (reply : Nat → Prop)
    (covers : ∀ n, (∃ j, j ≤ n ∧ P j) → reply n)
    (sound : ∀ n, reply n → ∃ j, P j) :
    ∃ f, (∀ n, reply n → P f) ∧
      ∀ n, (reply n ∧ ∃ j, j ≤ min n f ∧ P j) ↔ ∃ j, j ≤ n ∧ P j := by
  by_cases some : ∃ j, P j
  · obtain ⟨f, hit⟩ := some
    refine ⟨f, fun _ _ => hit, fun n => ?_⟩
    constructor
    · rintro ⟨_, j, hj, ok⟩
      exact ⟨j, by omega, ok⟩
    · rintro ⟨j, hj, ok⟩
      refine ⟨covers n ⟨j, hj, ok⟩, ?_⟩
      by_cases early : j ≤ f
      · exact ⟨j, by omega, ok⟩
      · exact ⟨f, by omega, hit⟩
  · refine ⟨0, fun n r => (some (sound n r)).elim, fun n => ?_⟩
    exact iff_of_false (fun h => some (sound n h.1)) (fun ⟨j, _, hj⟩ => some ⟨j, hj⟩)

-- Restart a computation of description length e and cost T at stages
-- s with e ≤ s, for at most 2^s simulated steps per program.
theorem stage (e T : Nat) :
    ∃ s : Nat, 1 ≤ s ∧ e ≤ s ∧ T ≤ 2^s ∧ 2^s ≤ 2^(e+1)*(T+1) := by
  let j := Nat.log 2 (T+1)
  refine ⟨e+1+j, by omega, by omega, ?_, ?_⟩
  · have time : T+1 < 2^(j+1) := Nat.lt_pow_succ_log_self (by decide) _
    exact le_trans (by omega : T ≤ 2^(j+1)) (Nat.pow_le_pow_right (by decide) (by omega))
  · rw [Nat.pow_add]
    exact Nat.mul_le_mul_left _ (Nat.pow_log_le_self _ (Nat.succ_ne_zero _))

-- A fixed exponent can be chosen separately for each bound in the
-- analysis while the actual cost function remains the same.
def Small (L : Nat → Nat) : Prop :=
  ∀ a : Nat, 0 < a → ∃ c : Nat, ∀ n, (L n)^a ≤ c*(n+1)

theorem fromRaces (L : Nat → Nat)
    (race : ∀ a : Nat, 0 < a → ∃ c : Nat, ∀ n, ∃ j : Nat,
      (j-1)^a ≤ n+1 ∧ L n ≤ c*(j+1)) :
    Small L := by
  intro a ha
  obtain ⟨c, performance⟩ := race a ha
  refine ⟨(3*c)^a, fun n => ?_⟩
  obtain ⟨j, minimal, time⟩ := performance n
  let d := max 1 (j-1)
  have mag : d^a ≤ n+1 := by
    by_cases small : j ≤ 2
    · rw [show d = 1 by unfold d; omega, Nat.one_pow]
      omega
    · rwa [show d = j-1 by unfold d; omega]
  have fit : L n ≤ 3*c*d := by
    have le := Nat.mul_le_mul_left c (show j+1 ≤ 3*d by unfold d; omega)
    rw [← Nat.mul_assoc, Nat.mul_comm c 3] at le
    exact le_trans time le
  calc
    (L n)^a ≤ (3*c*d)^a := Nat.pow_le_pow_left fit _
    _ = (3*c)^a*d^a := Nat.mul_pow _ _ _
    _ ≤ (3*c)^a*(n+1) := Nat.mul_le_mul_left _ mag

theorem substitution {L T : Nat → Nat} (small : Small L) (d C : Nat)
    (pos : 0 < d) (poly : ∀ n, T n + 1 ≤ C * (n+1)^d) :
    Small (fun n => L (T n)) := by
  intro a ha
  obtain ⟨c, h⟩ := small (a*d) (Nat.mul_pos ha pos)
  refine ⟨c*C, fun n => ?_⟩
  apply (Nat.pow_le_pow_iff_left (Nat.ne_of_gt pos)).mp
  calc
    ((L (T n))^a)^d = (L (T n))^(a*d) := (Nat.pow_mul _ _ _).symm
    _ ≤ c*(T n+1) := h (T n)
    _ ≤ c*(C*(n+1)^d) := Nat.mul_le_mul_left c (poly n)
    _ = c*C*(n+1)^d := (Nat.mul_assoc _ _ _).symm
    _ ≤ (c*C)^d*(n+1)^d := Nat.mul_le_mul_right _ (Nat.le_pow pos)
    _ = (c*C*(n+1))^d := (Nat.mul_pow _ _ _).symm

-- Sublinear binary log of the translation time. No effective rate is needed.
theorem sublinear {L : Nat → Nat} (small : Small L) (b : Nat) :
    ∃ N, ∀ n ≥ N, b*L n ≤ n := by
  obtain ⟨c, h⟩ := small 2 (by decide)
  refine ⟨2*(b^2*c)+1, fun n hn => ?_⟩
  apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
  calc
    (b*L n)^2 = b^2*(L n)^2 := Nat.mul_pow _ _ _
    _ ≤ b^2*(c*(n+1)) := Nat.mul_le_mul_left _ (h n)
    _ = b^2*c*(n+1) := (Nat.mul_assoc _ _ _).symm
    _ ≤ b^2*c*(2*n) := Nat.mul_le_mul_left _ (by omega)
    _ = 2*(b^2*c)*n := by rw [← Nat.mul_assoc, Nat.mul_comm (b^2*c) 2]
    _ ≤ n*n := Nat.mul_le_mul_right _ (by omega)
    _ = n^2 := (Nat.pow_two n).symm

#print axioms stopAtFirst
#print axioms stage
#print axioms fromRaces
#print axioms substitution
#print axioms sublinear
end Deadline
