import Mathlib.Data.Nat.Log
import Mathlib.Data.Fintype.Prod

/- A lower bound on cells in the actual (unoptimized) unary threshold table.
   It is not a lower bound on circuits computing a threshold. -/
namespace SelectorCone

theorem split (D : ℕ) (big : 8 ≤ D) :
    let k := Nat.clog 2 ((D+4)/4)
    let q := 4 * 2^(k-2)
    2 ≤ k ∧ D < 4*q ∧ 2*q ≤ D := by
  let k := Nat.clog 2 ((D+4)/4)
  have upper : (D+4)/4 ≤ 2^k := Nat.le_pow_clog (by decide) _
  have lower : 2^(k-1) < (D+4)/4 := Nat.pow_pred_clog_lt_self (by decide) (by omega)
  have hk : 2 ≤ k := by
    by_contra bad
    have : k = 0 ∨ k = 1 := by omega
    rcases this with a|a <;> rw [a] at upper <;> simp at upper <;> omega
  have e : 2^k = 4 * 2^(k-2) := by
    calc
      2^k = 2^(2+(k-2)) := by rw [Nat.add_sub_cancel' hk]
      _ = _ := by rw [pow_add]; rfl
  have e' : 2^k = 2^(k-1) * 2 := by rw [← pow_succ, Nat.sub_add_cancel (by omega)]
  change 2 ≤ k ∧ D < 4*(4*2^(k-2)) ∧ 2*(4*2^(k-2)) ≤ D
  omega

-- A cell (i,t) asks for at least t ones among the first i unary bits.
def inside (u : ℕ × ℕ) := 0 < u.2 ∧ u.2 < u.1

theorem square (D q : ℕ) (wide : 2*q ≤ D) (cells : Finset (ℕ × ℕ))
    (root : (D,q) ∈ cells)
    (parents : ∀ i t, (i,t) ∈ cells → inside (i,t) →
      (i-1,t) ∈ cells ∧ (i-1,t-1) ∈ cells) :
    ∃ f : Fin q × Fin q → ℕ × ℕ, Function.Injective f ∧
      ∀ x, f x ∈ cells ∧ inside (f x) := by
  have block (a b : ℕ) (ha : a < q) (hb : b < q) :
      (D-a-b,q-b) ∈ cells := by
    induction b with
    | zero =>
      simp only [Nat.sub_zero]
      induction a with
      | zero => simpa using root
      | succ a ih =>
        have h := parents (D-a) q (ih (by omega)) (by unfold inside; dsimp; omega)
        simpa [Nat.sub_sub] using h.1
    | succ b ih =>
      have h := parents (D-a-b) (q-b) (ih (by omega)) (by unfold inside; dsimp; omega)
      simpa only [Nat.sub_sub (D-a) b 1, Nat.sub_sub q b 1] using h.2
  refine ⟨fun x => (D-x.1.val-x.2.val, q-x.2.val), ?_, ?_⟩
  · rintro ⟨a,b⟩ ⟨c,d⟩ eq
    simp only [Prod.mk.injEq] at eq
    exact Prod.ext (Fin.ext (by dsimp; omega)) (Fin.ext (by dsimp; omega))
  · intro x
    exact ⟨block _ _ x.1.isLt x.2.isLt, by unfold inside; dsimp; omega⟩

theorem count (D q : ℕ) (wide : 2*q ≤ D) (cells : Finset (ℕ × ℕ))
    (root : (D,q) ∈ cells)
    (parents : ∀ i t, (i,t) ∈ cells → inside (i,t) →
      (i-1,t) ∈ cells ∧ (i-1,t-1) ∈ cells) :
    q*q ≤ (cells.filter (fun u : ℕ × ℕ => 0 < u.2 ∧ u.2 < u.1)).card := by
  obtain ⟨f,inj,ok⟩ := square D q wide cells root parents
  have h := Finset.card_le_card_of_injOn (s := Finset.univ) (t := cells.filter
    (fun u : ℕ × ℕ => 0 < u.2 ∧ u.2 < u.1)) f
    (fun x _ => Finset.mem_filter.mpr (ok x)) inj.injOn
  simpa using h

#print axioms split
#print axioms count
end SelectorCone
