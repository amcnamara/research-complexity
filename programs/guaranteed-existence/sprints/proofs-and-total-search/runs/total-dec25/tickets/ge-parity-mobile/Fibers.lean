import RankTest

/-! Parseval and finite fibers. Use unnormalized Fourier coefficients,
so the same positive scale occurs on both sides of every comparison. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {X I Y : Type} [Fintype X] [Fintype I] [Fintype Y]

def cf (u f : X → ℝ) : ℝ := ∑ x, u x * f x

def energy (f : X → ℝ) : ℝ := ∑ x, (f x)^2

def Isometry (u : I → X → ℝ) (c : ℝ) :=
  ∀ f, (∑ i, cf (u i) f ^ 2) = c * energy f

def fiber (τ : X → Y) (y : Y) : Finset X := univ.filter fun x => τ x = y

def smooth (τ : X → Y) (g : X → ℝ) (x : X) :=
  (∑ z ∈ fiber τ (τ x), g z) / (fiber τ (τ x)).card

def Reads (τ : X → Y) (u : X → ℝ) := ∀ x y, τ x = τ y → u x = u y

theorem group_sum (τ : X → Y) (g : X → ℝ) :
    (∑ y, ∑ x ∈ fiber τ y, g x) = ∑ x, g x := sum_fiberwise univ τ g

theorem smooth_cf {τ : X → Y} {u : X → ℝ} (r : Reads τ u) (g : X → ℝ) :
    cf u g = cf u (smooth τ g) := by
  unfold cf
  rw [← group_sum τ,← group_sum τ (fun x => u x * smooth τ g x)]
  apply sum_congr rfl
  intro y _
  by_cases e : (fiber τ y).Nonempty
  · obtain ⟨z,hz⟩ := e
    have pos : ((fiber τ y).card : ℝ) ≠ 0 := by
      exact_mod_cast (card_pos.mpr (show (fiber τ y).Nonempty from ⟨z,hz⟩)).ne'
    have flat (x : X) (h : x ∈ fiber τ y) : u x = u z :=
      r x z ((mem_filter.mp h).2.trans (mem_filter.mp hz).2.symm)
    rw [sum_congr rfl (fun x hx => congrArg (· * g x) (flat x hx)),← mul_sum]
    have eq (x : X) (hx : x ∈ fiber τ y) :
        u x * smooth τ g x = u z * ((∑ a ∈ fiber τ y, g a) / (fiber τ y).card) := by
      rw [flat x hx,smooth,(mem_filter.mp hx).2]
    rw [sum_congr rfl eq,sum_const,nsmul_eq_mul]
    field_simp
  simp [not_nonempty_iff_eq_empty.mp e]

omit [Fintype Y] in
theorem rare_cell (τ : X → Y) (y : Y) (f h : X → ℝ) (b : ℝ)
    (small : (∑ x ∈ fiber τ y, h x ^ 2) ≤ (fiber τ y).card * b) :
    (∑ x ∈ fiber τ y, smooth τ (fun z => h z * f z) x ^ 2) ≤
      b * ∑ x ∈ fiber τ y, f x ^ 2 := by
  by_cases e : (fiber τ y).Nonempty
  · have pos : (0:ℝ) < (fiber τ y).card := by exact_mod_cast card_pos.mpr e
    have eq (x : X) (hx : x ∈ fiber τ y) :
        smooth τ (fun z => h z * f z) x ^ 2 =
        ((∑ a ∈ fiber τ y, h a * f a) / (fiber τ y).card)^2 := by
      simp only [smooth,(mem_filter.mp hx).2]
    rw [sum_congr rfl eq,sum_const,nsmul_eq_mul,div_pow]
    have cs := (sum_mul_sq_le_sq_mul_sq (fiber τ y) h f).trans
      (mul_le_mul_of_nonneg_right small (by positivity))
    rw [mul_div_assoc',div_le_iff₀ (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_left cs pos.le]
  simp [not_nonempty_iff_eq_empty.mp e]

theorem projection {u : I → X → ℝ} {c b : ℝ} (iso : Isometry u c) (hc : 0 ≤ c)
    (τ : X → Y) (f h : X → ℝ)
    (small : ∀ y, (∑ x ∈ fiber τ y, h x ^ 2) ≤ (fiber τ y).card * b) :
    (∑ i, if Reads τ (u i) then cf (u i) (fun z => h z * f z) ^ 2 else 0) ≤
      b * ∑ i, cf (u i) f ^ 2 := by
  refine le_trans (b := ∑ i, cf (u i) (smooth τ (fun z => h z * f z)) ^ 2) (sum_le_sum ?_) ?_
  · intro i _
    split
    · rename_i r
      rw [smooth_cf r]
    exact sq_nonneg _
  rw [iso,iso,mul_left_comm b c]
  apply mul_le_mul_of_nonneg_left _ hc
  unfold energy
  rw [← group_sum τ,← group_sum τ (fun x => f x ^ 2),mul_sum]
  exact sum_le_sum fun y _ => rare_cell τ y f h b (small y)

#print axioms Mobile.projection
end
end Mobile
