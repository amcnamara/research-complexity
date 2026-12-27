import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.Insert
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Positive association for a finite list of independent inclusion
probabilities. The observer's supplier samples use unequal probabilities.
Duplicates are allowed, and insertion forms a set. -/

namespace SampleLibrary
variable {X : Type}

def avg : List (X × ℝ) → (Set X → ℝ) → ℝ
  | [], f => f ∅
  | (x,p) :: l, f =>
    (1-p) * avg l f + p * avg l (fun s => f (insert x s))

def Valid (l : List (X × ℝ)) : Prop :=
  ∀ a ∈ l, 0 ≤ a.2 ∧ a.2 ≤ 1

lemma mono_avg {l : List (X × ℝ)} (h : Valid l) (f g : Set X → ℝ)
    (le : ∀ s, f s ≤ g s) :
    avg l f ≤ avg l g := by
  induction l generalizing f g with
  | nil => exact le ∅
  | cons a l ih =>
    rcases a with ⟨x,p⟩
    have hp : 0 ≤ p ∧ p ≤ 1 := h (x,p) (by simp)
    have hl : Valid l := fun b hb => h b (List.mem_cons_of_mem _ hb)
    simp only [avg]
    exact add_le_add (mul_le_mul_of_nonneg_left (ih hl f g le) (sub_nonneg.mpr hp.2))
      (mul_le_mul_of_nonneg_left
        (ih hl (fun s => f (insert x s)) (fun s => g (insert x s))
          (fun s => le (insert x s))) hp.1)

theorem association {l : List (X × ℝ)} (h : Valid l) (f g : Set X → ℝ)
    (hf : Monotone f) (hg : Monotone g) :
    avg l f * avg l g ≤ avg l (fun s => f s * g s) := by
  induction l generalizing f g with
  | nil => exact le_rfl
  | cons a l ih =>
    rcases a with ⟨x,p⟩
    have hp : 0 ≤ p ∧ p ≤ 1 := h (x,p) (by simp)
    have hq := sub_nonneg.mpr hp.2
    have hl : Valid l := fun b hb => h b (List.mem_cons_of_mem _ hb)
    let u : Set X → ℝ := fun s => f (insert x s)
    let v : Set X → ℝ := fun s => g (insert x s)
    have hu : Monotone u := fun _ _ sub => hf (Set.insert_subset_insert sub)
    have hv : Monotone v := fun _ _ sub => hg (Set.insert_subset_insert sub)
    have df := sub_nonneg.mpr (mono_avg hl f u (fun _ => hf (Set.subset_insert _ _)))
    have dg := sub_nonneg.mpr (mono_avg hl g v (fun _ => hg (Set.subset_insert _ _)))
    have cov := mul_nonneg (mul_nonneg hp.1 hq) (mul_nonneg df dg)
    change ((1-p)*avg l f + p*avg l u) * ((1-p)*avg l g + p*avg l v) ≤
      (1-p)*avg l (fun s => f s * g s) + p*avg l (fun s => u s * v s)
    calc
      _ ≤ (1-p)*(avg l f * avg l g) + p*(avg l u * avg l v) := by
        linarith only [cov]
      _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_left (ih hl f g hf hg) hq)
        (mul_le_mul_of_nonneg_left (ih hl u v hu hv) hp.1)

#print axioms association
end SampleLibrary
