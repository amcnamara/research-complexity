import Slice

/- Compare independent blocks with their prescribed mask sizes. The same
   function of the whole hidden set is used at every step. -/
namespace LiftCheck
open Finset
noncomputable section

variable {α : Type} [DecidableEq α]

structure Block (α : Type) where
  n : ℕ
  slot : Finset (Fin n)
  pos : Fin n → α

variable (b : ℝ) (f : Finset α → ℝ)

def randomMask : List (Block α) → Finset α → ℝ
  | [], H => f H
  | B :: L, H => draw b (fun T => randomMask L (H ∪ T.image B.pos))

def fixedSize : List (Block α) → Finset α → ℝ
  | [], H => f H
  | B :: L, H => slice B.slot (fun T => fixedSize L (H ∪ T.image B.pos))

theorem fixed_anti (hf : Antitone f) (L : List (Block α)) :
    Antitone (fixedSize f L) := by
  induction L with
  | nil => exact hf
  | cons B L ih =>
    intro H K h
    simp only [fixedSize]
    exact slice_mono _ (fun _ => ih (union_subset_union h (Subset.refl _)))

theorem fixed_range (hf : ∀ H, 0 ≤ f H ∧ f H ≤ 1) (L : List (Block α)) (H : Finset α) :
    0 ≤ fixedSize f L H ∧ fixedSize f L H ≤ 1 := by
  induction L generalizing H with
  | nil => exact hf H
  | cons B L ih =>
    rw [fixedSize]
    constructor
    · exact (slice_const B.slot 0).symm.le.trans (slice_mono _ fun _ => (ih _).1)
    · exact (slice_mono _ fun _ => (ih _).2).trans (slice_const B.slot 1).le

theorem add_error {γ : Type} [Fintype γ] [DecidableEq γ]
    (hb : 0 ≤ b) (hb' : b ≤ 1) (u v : Finset γ → ℝ) (c : ℝ)
    (h : ∀ T, u T ≤ v T + c) : draw b u ≤ draw b v + c := by
  calc
    _ ≤ draw b (fun T => v T + c) :=
      sum_le_sum fun T _ => mul_le_mul_of_nonneg_left (h T) (mass_pos b hb hb' T)
    _ = draw b v + draw b (fun _ : Finset γ => c) := by
      simp only [draw, mul_add, sum_add_distrib]
    _ = _ := by rw [draw_const]

theorem compareBlocks (hb : 0 ≤ b) (hb' : b ≤ 1)
    (hf : Antitone f) (rng : ∀ H, 0 ≤ f H ∧ f H ≤ 1)
    (L : List (Block α)) (H : Finset α) (c : ℝ)
    (loss : ∀ B ∈ L, Real.exp ((B.slot.card : ℝ) - b*B.n/2) ≤ c) :
    randomMask b f L H ≤ fixedSize f L H + L.length * c := by
  induction L generalizing H with
  | nil => simp [randomMask, fixedSize]
  | cons B L ih =>
    let u := fun T : Finset (Fin B.n) => randomMask b f L (H ∪ T.image B.pos)
    let v := fun T : Finset (Fin B.n) => fixedSize f L (H ∪ T.image B.pos)
    have ha : Antitone v := fun _ _ h => fixed_anti f hf L
      (union_subset_union (Subset.refl _) (image_mono B.pos h))
    have hr : ∀ T, 0 ≤ v T ∧ v T ≤ 1 := fun _ => fixed_range f rng L _
    have ha' := oneBlock b hb hb' B.slot v ha (fun T => (hr T).1) (fun T => (hr T).2)
    rw [Fintype.card_fin] at ha'
    have he := loss B (List.mem_cons_self ..)
    have tail : ∀ T, u T ≤ v T + L.length * c :=
      fun _ => ih _ (fun D h => loss D (List.mem_cons_of_mem _ h))
    change draw b u ≤ slice B.slot v + (B :: L).length * c
    have hx := add_error b hb hb' u v (L.length*c) tail
    rw [List.length_cons, Nat.cast_add, Nat.cast_one]
    linarith

/-- Each active block has at least d-1 zeros, and uses at most g of them. -/
theorem budget (hb : 0 ≤ b) (hb' : b ≤ 1)
    (hf : Antitone f) (rng : ∀ H, 0 ≤ f H ∧ f H ≤ 1)
    (L : List (Block α)) (r d g : ℕ) (δ : ℝ)
    (hr : 0 < r) (hδ : 0 < δ)
    (count : L.length ≤ r) (size : ∀ B ∈ L, d ≤ B.n + 1 ∧ B.slot.card ≤ g)
    (price : 2 * ((g:ℝ) + Real.log (2*r/δ)) ≤ b * (d - 1 : ℝ)) :
    randomMask b f L ∅ ≤ fixedSize f L ∅ + δ/2 := by
  have loss (B : Block α) (h : B ∈ L) :
      Real.exp ((B.slot.card : ℝ) - b*B.n/2) ≤ δ/(2*r) := by
    obtain ⟨hn, hg⟩ := size B h
    have hn' : (d:ℝ) ≤ B.n + 1 := by exact_mod_cast hn
    have hg' : (B.slot.card:ℝ) ≤ g := by exact_mod_cast hg
    calc
      _ ≤ Real.exp (-Real.log (2*r/δ)) := by
        apply Real.exp_le_exp.mpr
        linarith [mul_le_mul_of_nonneg_left (sub_le_iff_le_add.mpr hn') hb]
      _ = _ := by rw [Real.exp_neg, Real.exp_log (by positivity), inv_div]
  apply (compareBlocks b f hb hb' hf rng L ∅ _ loss).trans
  apply add_le_add le_rfl
  calc
    _ ≤ (r:ℝ) * (δ/(2*r)) :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast count) (by positivity)
    _ = _ := by
      have : (r:ℝ) ≠ 0 := by positivity
      field_simp
      ring

#print axioms compareBlocks
#print axioms budget
end
end LiftCheck
