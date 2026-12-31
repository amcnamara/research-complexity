import SlqQuery
import SlqSelection

/- Connect the real recovery minimum to the first CHECK's price test.
   All labels count, including labels outside an optimal policy. -/
namespace SlqStep
open SlqQuery SlqCheck
noncomputable section

variable {u : ℕ}

theorem hard (hu : 0 < u) : queryBound u (T u) := by
  intro D
  by_contra! h
  choose S hS hs using h
  let a₀ : Request u := fun _ => ⟨0, Nat.pow_pos hu⟩
  have pos := hs a₀
  have hmin : T u ≤ T u - 1 :=
    (attained u).2 (show T u - 1 ∈ budgets u from
      ⟨D, S, fun a => Nat.le_sub_one_of_lt (hs a), hS⟩)
  omega

theorem exactBound (hu : 0 < u) (t : ℕ) : queryBound u t ↔ t ≤ T u := by
  constructor
  · intro h
    obtain ⟨D, S, hs, hS⟩ := (attained u).1
    obtain ⟨a, ha⟩ := h D
    exact (ha (S a) (hS a)).trans (hs a)
  · intro ht D
    obtain ⟨a, ha⟩ := hard hu D
    exact ⟨a, fun s hs => ht.trans (ha s hs)⟩

theorem exactStep (hu : 0 < u) (M N : ℕ) :
    pointwise u M N ↔ N + T u ≤ M := by
  refine ⟨dropCost (hard hu), fun h => ?_⟩
  obtain ⟨D, S, hs, hS⟩ := (attained u).1
  exact ⟨D, fun a v _ => ⟨S a, hS a v, (Nat.add_le_add_left (hs a) N).trans h⟩⟩

/-- One legal price before the choice of any subset of the physical labels. -/
theorem force (hu : 0 < u) {I : Type} [Fintype I] (D : I → Square u)
    (cap : Fintype.card I ≤ u^3) :
    ∃ (a : Request u) (v : Vec u), legal v ∧ ∀ S : Finset I,
      outer a v ∈ Submodule.span ℝ (D '' (S : Set I)) → T u ≤ S.card := by
  classical
  obtain ⟨ix⟩ : Nonempty (I ↪ SlqQuery.Index u) :=
    Function.Embedding.nonempty_of_card_le (by simpa [SlqQuery.Index] using cap)
  let w : Store u := Function.extend ix D (fun _ => 0)
  obtain ⟨a, ha⟩ := hard hu w
  obtain ⟨v, hv, hit⟩ := decisive w a
  refine ⟨a, v, hv, fun S hS => ?_⟩
  have hw (i : I) : w (ix i) = D i := ix.injective.extend_apply _ _ _
  have hi : outer a v ∈ selected w (S.image ix) := by
    unfold selected
    rw [Finset.coe_image, Set.image_image]
    simp_rw [hw]
    exact hS
  exact (ha _ (hit _ hi)).trans Finset.card_image_le

def reg (u : ℕ) := Nat.clog 2 (u^5)
def steps (n u : ℕ) := n / (2 * reg u)

theorem registers (hu : 0 < u) : 5 * Nat.log 2 u ≤ reg u := by
  apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
  rw [Nat.mul_comm, pow_mul]
  exact (Nat.pow_le_pow_left (Nat.pow_log_le_self 2 hu.ne') 5).trans
    (Nat.le_pow_clog (by decide) _)

theorem fit {n : ℕ} (size : u = n / 5) (hu : 128 ≤ u) :
    2 * steps n u ≤ u ∧ 2*u + steps n u * reg u ≤ n := by
  have hl : 7 ≤ Nat.log 2 u := Nat.le_log_of_pow_le (by decide) hu
  have hr := registers (show 0 < u by omega)
  have hb : 2 * (steps n u * reg u) ≤ n := by
    rw [show 2 * (steps n u * reg u) = 2 * reg u * steps n u by ring]
    exact Nat.mul_div_le _ _
  have he := Nat.mul_le_mul_left (steps n u) (show 6 ≤ reg u by omega)
  omega

/-- Least starting cost in the pointwise test, with the large-cost escape.
    Realizing this sequence by physical objects is a separate requirement. -/
theorem sharp {n : ℕ} (size : u = n / 5) (hu : 128 ≤ u) :
    IsLeast {m | ∃ H : ℕ → ℕ, H 0 = m ∧
      ∀ j, j < steps n u → 2 * H j ≤ u^3 → pointwise u (H j) (H (j+1))}
      (steps n u * T u) := by
  have hp : 0 < u := by omega
  constructor
  · refine ⟨fun j => (steps n u - j) * T u, by simp, fun j hj _ => ?_⟩
    rw [exactStep hp]
    change (steps n u - (j + 1)) * T u + T u ≤ (steps n u - j) * T u
    rw [← Nat.succ_mul, show (steps n u - (j+1)).succ = steps n u - j by omega]
  · rintro _ ⟨H, rfl, h⟩
    exact chain H (hard hp) ((attained u).2 (fallback u)) (fit size hu).1 h

theorem ceiling (n : ℕ) (hu : 0 < u) (big : 1048576 < Nat.log 2 u) :
    10 * (Nat.log 2 u)^2 * (steps n u * T u) ≤ 1048576 * n * u^2 := by
  have hk : 10 * Nat.log 2 u * steps n u ≤ n :=
    (Nat.mul_le_mul_right _ (show 10 * Nat.log 2 u ≤ 2 * reg u by
      have := registers hu
      omega)).trans (Nat.mul_div_le _ _)
  calc
    _ = (10 * Nat.log 2 u * steps n u) * (Nat.log 2 u * T u) := by ring
    _ ≤ n * (1048576 * u^2) := Nat.mul_le_mul hk (rate u hu big).1
    _ = _ := by ring

#print axioms exactBound
#print axioms exactStep
#print axioms force
#print axioms fit
#print axioms sharp
#print axioms ceiling
end
end SlqStep
