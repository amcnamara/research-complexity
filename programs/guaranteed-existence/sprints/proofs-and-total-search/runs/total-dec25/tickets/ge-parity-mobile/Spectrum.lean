import Overlap

/-! Transfer from a count on observation cells to a bound on the entire
spectrum. No independence between different choices of test is assumed. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {V X I R A : Type} [AddCommGroup V] [Module K V] [Finite V]
  [Fintype X] [Fintype I] [Fintype R] [Fintype A] {k j : ℕ}

def rare (Y : X → Set V) (p : Maps V j) (τ : X → A) (b : ℝ) :=
  ∀ a, (∑ x ∈ fiber τ a, if Full j (p '' Y x) then (1:ℝ) else 0) ≤
    (fiber τ a).card * b

omit [Fintype A] [Finite V] in
theorem weighted_rare {Y : X → Set V} {p : Maps V j} {τ : X → A} {b : ℝ}
    (h : rare Y p τ b) (a : A) :
    (∑ x ∈ fiber τ a, masked Y p x ^ 2) ≤ (fiber τ a).card * (25^j * b) := by
  have step (x : X) : masked Y p x ^ 2 ≤
      25^j * (if Full j (p '' Y x) then (1:ℝ) else 0) := by
    unfold masked
    split
    · rw [mul_one,show (25:ℝ) = 5^2 by norm_num,← pow_mul,mul_comm 2,pow_mul,← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) (test_bound ..) _
    next e => rw [test,if_neg e]; simp
  have bound := sum_le_sum (s := fiber τ a) (fun x _ => step x)
  rw [← mul_sum] at bound
  rw [mul_left_comm _ (25^j)]
  exact bound.trans (mul_le_mul_of_nonneg_left (h a) (by positivity))

variable {u : I → X → ℝ} {c b : ℝ}

omit [Finite V] in
theorem one_map (iso : Isometry u c) (hc : 0 ≤ c)
    (Y : X → Set V) (f : X → ℝ) (C : I → Submodule K V)
    (p : Maps V j) (τ : R → X → A)
    (cover : ∀ i, cf (u i) f ≠ 0 → C i ≤ LinearMap.ker p → ∃ r, Reads (τ r) (u i))
    (count : ∀ r, rare Y p (τ r) (b^j)) :
    (∑ i, charge Y f (u i) (C i) p) ≤
      Fintype.card R * ((25*b)^j * ∑ i, cf (u i) f ^ 2) := by
  let F (r : R) (i : I) := if Reads (τ r) (u i)
    then cf (u i) (fun x => masked Y p x * f x)^2 else 0
  have nonneg (r : R) (i : I) : 0 ≤ F r i := by unfold F; split <;> positivity
  refine le_trans (b := ∑ i, ∑ r, F r i) (sum_le_sum ?_) ?_
  · intro i _
    unfold charge
    split
    next h =>
      obtain ⟨r,hr⟩ := cover i h.1 h.2
      have le := single_le_sum (s := univ) (f := fun r => F r i) (fun r _ => nonneg r i)
        (mem_univ r)
      simpa only [F,if_pos hr] using le
    exact sum_nonneg fun r _ => nonneg r i
  rw [sum_comm,mul_pow,← nsmul_eq_mul,← card_univ,← sum_const]
  exact sum_le_sum fun r _ => projection iso hc (τ r) f _ (weighted_rare (count r))

theorem spectrum (iso : Isometry u c) (hc : 0 ≤ c) (hb : 0 ≤ b)
    (Y : X → Set V) (f : X → ℝ) (C : I → Submodule K V)
    (size : finrank K V ≤ k) (supp : ∀ x, f x ≠ 0 → (Y x).Nonempty)
    (orth : ∀ i, cf (u i) f ≠ 0 →
      (∑ x, if (Y x ∩ C i).Nonempty then u i x * f x else 0) = 0)
    (τ : ∀ d, Maps V (d+1) → R → X → A)
    (cover : ∀ d < k, ∀ p i, cf (u i) f ≠ 0 → C i ≤ LinearMap.ker p →
      ∃ r, Reads (τ d p r) (u i))
    (count : ∀ d < k, ∀ p r, rare Y p (τ d p r) (b^(d+1))) :
    (∑ i, cf (u i) f ^ 2) ≤ k * Fintype.card R *
      (∑ d ∈ range k, (2^k * (25*b))^(d+1)) * ∑ i, cf (u i) f ^ 2 := by
  have aff := sum_le_sum (s := univ) (fun i _ => shared Y f (u i) (C i) size supp (orth i))
  rw [← mul_sum,sum_comm] at aff
  refine aff.trans ?_
  rw [mul_assoc,mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [sum_mul,mul_sum]
  apply sum_le_sum
  intro d hd
  rw [sum_comm]
  have all := sum_le_card_nsmul (univ : Finset (Maps V (d+1))) _ _
    (fun p _ => one_map iso hc Y f C p (τ d p) (cover d (mem_range.mp hd) p)
      (count d (mem_range.mp hd) p))
  rw [card_univ,maps_card,nsmul_eq_mul,Nat.cast_pow,Nat.cast_ofNat,pow_mul] at all
  refine all.trans ?_
  rw [mul_pow (2^k) (25*b)]
  have le : ((2:ℝ)^finrank K V)^(d+1) ≤ (2^k)^(d+1) := by gcongr; norm_num
  convert mul_le_mul_of_nonneg_right le
    (show (0:ℝ) ≤ Fintype.card R * ((25*b)^(d+1) * ∑ i, cf (u i) f ^ 2) by positivity) using 1
  ring

#print axioms Mobile.spectrum
end
end Mobile
