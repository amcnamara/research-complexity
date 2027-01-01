
/-! Append to the published Contact.lean of om-check-coeff at ee0e8a442.
Only Contact.limitProducts is used. See the replay command in the report. -/
namespace SmallLoss
open Finset Filter Topology

variable {I J B : Type} [Fintype B]

/-- A nonnegative limit term with vanishing minors is still one product.
No bound on the separate factors is necessary. -/
theorem term (a : I → J → ℝ) (hn : ∀ i j, 0 ≤ a i j)
    (h : ∀ i j k l, a i j * a k l = a i l * a k j) :
    ∃ x : I → ℝ, ∃ y : J → ℝ, (∀ i, 0 ≤ x i) ∧ (∀ j, 0 ≤ y j) ∧
      ∀ i j, x i * y j = a i j := by
  by_cases hv : ∃ i j, a i j ≠ 0
  · obtain ⟨k,l,hkl⟩ := hv
    refine ⟨fun i => a i l, fun j => a k j / a k l,
      fun i => hn i l, fun j => div_nonneg (hn k j) (hn k l), ?_⟩
    intro i j
    rw [← mul_div_assoc, div_eq_iff hkl, h i l k j]
  · push_neg at hv
    exact ⟨fun _ => 0, fun _ => 0, fun _ => le_rfl, fun _ => le_rfl, by simp [hv]⟩

def Fits (B : Type) [Fintype B] (g : I → J → ℝ) : Prop :=
  ∃ u : B → I → ℝ, ∃ v : B → J → ℝ, (∀ b i, 0 ≤ u b i) ∧ (∀ b j, 0 ≤ v b j) ∧
    ∀ i j, (∑ b, u b i * v b j) = g i j

variable [Fintype I] [Fintype J]

/-- Row probes may move, and the dictionary may be refitted at every scale.
A separate good probe per target row on the same scale is enough. -/
theorem probes {D : Type} (g : I → J → ℝ) (t : ℕ → ℝ) (ht : ∀ n, 0 < t n)
    (u : ℕ → B → D → ℝ) (v : ℕ → B → J → ℝ) (z : ℕ → I → D)
    (hu : ∀ n b x, 0 ≤ u n b x) (hv : ∀ n b j, 0 ≤ v n b j)
    (M : ℝ) (bound : ∀ n i j, (∑ b, u n b (z n i) * v n b j) ≤ t n * M)
    (lim : ∀ i j, Tendsto (fun n => (∑ b, u n b (z n i) * v n b j) / t n)
      atTop (𝓝 (g i j))) : Fits B g := by
  let p := fun n b i j => (u n b (z n i) * v n b j) / t n
  have he (n i j) : (∑ b, p n b i j) = (∑ b, u n b (z n i) * v n b j) / t n :=
    by unfold p; simp only [div_eq_mul_inv, sum_mul]
  have hb (n i j) : (∑ b, p n b i j) ≤ M := by
    rw [he, div_le_iff₀ (ht n), mul_comm M]
    exact bound n i j
  have hc (n b i j k l) : p n b i j * p n b k l = p n b i l * p n b k j := by
    unfold p
    ring
  obtain ⟨a, ha, hm, hs⟩ := Contact.limitProducts p g M
    (fun n b i j => div_nonneg (mul_nonneg (hu n b _) (hv n b j)) (ht n).le)
    hb hc (fun i j => by simp_rw [he]; exact lim i j)
  choose x y hxy using fun b => term (a b) (ha b) (hm b)
  refine ⟨x, y, fun b => (hxy b).1, fun b => (hxy b).2.1, fun i j => ?_⟩
  exact (sum_congr rfl fun b _ => (hxy b).2.2 i j).trans (hs i j)

/-- At a tied vertex the first-order joint loss is exact before a switch. -/
theorem scale (a m best q t : ℝ) :
    t * m + ((1-t)*a + t*best - ((1-t)*a + t*q)) = t*(m + (best-q)) := by
  ring

/-- A bad row on a whole patch gives a joint lower bound for a finite law. -/
theorem columnMass {D : Type} [Fintype D] (mu : D → ℝ) (err : D → J → ℝ)
    (bad : D → ℝ) (hn : ∀ i, 0 ≤ mu i)
    (h : ∀ i, bad i ≤ ∑ j, err i j) :
    (∑ i, mu i * bad i) ≤ ∑ j, ∑ i, mu i * err i j := by
  rw [sum_comm]
  refine sum_le_sum fun i _ => ?_
  rw [← mul_sum]
  exact mul_le_mul_of_nonneg_left (h i) (hn i)

#print axioms term
#print axioms probes
#print axioms scale
#print axioms columnMass
end SmallLoss
