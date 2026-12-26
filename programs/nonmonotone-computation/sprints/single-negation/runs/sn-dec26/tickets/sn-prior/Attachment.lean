import CslibFrontier.Computability.Circuit.Boolean.NegationTransfer.Padding
import CslibFrontier.Computability.Circuit.Boolean.NegationTransfer.Lower
import CslibFrontier.Computability.Circuit.Boolean.NegationTransfer.Upper
import CslibFrontier.Computability.Circuit.Boolean.NegationTransfer.Tardos
import CslibFrontier.Foundations.Data.Nat.Log

/-!
Use the actual control function and the library's circuit model.
For positive control length, exactly one seed preserves monotonicity.
The raw length pins the smaller allowance relative to Fischer's bound.
-/

open Cslib Cslib.Circuits.Boolean Cslib.Circuits.Boolean.NegationTransfer

namespace Adjacent

theorem increasing_iff {m b : ℕ} (h : BooleanFunction m) (hb : 0 < b) :
    Monotone (attach b h) ↔ ∀ x, h x = true := by
  constructor
  · intro inc x
    let allOn : BitString b := fun _ => true
    let allOff : BitString b := fun _ => false
    have comparable : Fin.append allOn (Fin.append allOff x) ≤
        Fin.append allOn (Fin.append allOn x) := by
      intro t
      refine Fin.addCases (fun i => ?_) (fun j => ?_) t
      · simp
      · refine Fin.addCases (fun i => ?_) (fun i => ?_) j <;> simp [allOn]
    have raised := Bool.le_iff_imp.mp (inc comparable)
    rw [attach_diag, attach_append] at raised
    apply raised
    rw [Bool.or_eq_true, decide_eq_true_eq]
    exact Or.inl ⟨⟨0, hb⟩, rfl, rfl⟩
  · intro all _ _ _
    simp [attach, all]

theorem budget {m r : ℕ} (pos : 0 < m) (cap : m ≤ 2 ^ r) :
    let b := 2 ^ r - 1
    Nat.clog 2 (b + (b + m) + 1) = if m = 1 then r + 1 else r + 2 := by
  intro b
  have hp : 0 < 2 ^ r := by positivity
  split
  · have len : b + (b + m) + 1 = 2 ^ (r + 1) := by
      rw [pow_succ]
      unfold b
      omega
    rw [len, Nat.clog_pow _ _ (by decide)]
  · apply Nat.le_antisymm
    · apply Nat.clog_le_of_le_pow
      rw [pow_succ, pow_succ]
      unfold b
      omega
    · apply (Nat.lt_clog_iff_pow_lt (by decide : 1 < 2)).mpr
      rw [pow_succ]
      unfold b
      omega

#print axioms increasing_iff
#print axioms budget
#print axioms isTest_of_attach
#print axioms exists_attach_of_monotone
#print axioms exists_attach_of_circuit
#print axioms adjacent_negation_transfer
#print axioms padded_negation_transfer
#print axioms tardos_negation_separation

end Adjacent
