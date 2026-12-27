import Grid
import Mathlib.Data.Fin.Tuple.Basic

/-! Build an ordered frame from the last coordinate to the first.
At most 2^k choices are forbidden after k independent choices. -/
noncomputable section
namespace SpanSource
open Finset
open scoped Classical

variable {F : Type} [Field F] {k d : ℕ}

def sums (v : Fin k → F) : Finset F :=
  univ.image (fun R : Finset (Fin k) => ∑ i ∈ R, v i)

def joinFrame (q : Σ _ : Fin k → F, F) : Fin (k+1) → F :=
  Fin.consEquiv (fun _ => F) (q.2,q.1)

omit [Field F] in
lemma joinFrame_inj : Function.Injective (joinFrame (F := F) (k := k)) := by
  rintro ⟨x,a⟩ ⟨y,b⟩ h
  have he : (a,x) = (b,y) := (Fin.consEquiv (fun _ => F)).injective h
  cases he
  rfl

def frames (U : Finset F) : (m : ℕ) → Finset (Fin m → F)
  | 0 => {fun _ => 0}
  | m+1 => ((frames U m).sigma (fun v => U \ sums v)).image joinFrame

theorem frame_grid (U : Finset F) (k : ℕ) :
    frames U k ⊆ Fintype.piFinset (fun _ => U) := by
  induction k with
  | zero =>
    intro v _
    exact Fintype.mem_piFinset.mpr (fun i => Fin.elim0 i)
  | succ k ih =>
    intro v hv
    rw [frames] at hv
    obtain ⟨⟨w,a⟩,hw,rfl⟩ := mem_image.mp hv
    obtain ⟨hw,ha⟩ := mem_sigma.mp hw
    refine Fintype.mem_piFinset.mpr ?_
    intro i
    cases i using Fin.cases with
    | zero => exact (mem_sdiff.mp ha).1
    | succ i => exact Fintype.mem_piFinset.mp (ih hw) i

lemma frame_step (U : Finset F) (k : ℕ) :
    U.card * (frames U k).card ≤ (frames U (k+1)).card + 2^k * (frames U k).card := by
  have each (v : Fin k → F) (_ : v ∈ frames U k) :
      U.card ≤ (U \ sums v).card + 2^k := by
    have cap : (sums v).card ≤ 2^k := card_image_le.trans (by
      simp only [card_univ,Fintype.card_finset,Fintype.card_fin,le_refl])
    exact (card_le_card (subset_union_left (s₂ := sums v) (s₁ := U))).trans
      (by rw [← card_sdiff_add_card]; exact Nat.add_le_add_left cap _)
  have h := sum_le_sum each
  rw [frames,card_image_of_injective _ joinFrame_inj,card_sigma]
  simpa only [sum_add_distrib,sum_const,nsmul_eq_mul,mul_comm] using h

lemma frame_loss (U : Finset F) (k : ℕ) :
    U.card ^ (k+1) ≤ U.card * (frames U k).card + 2^k * U.card ^ k := by
  induction k with
  | zero => simp [frames]
  | succ k ih =>
    have cap : (frames U k).card ≤ U.card^k := by
      apply (card_le_card (frame_grid U k)).trans
      simp [Fintype.card_piFinset]
    have step := frame_step U k
    have h : U.card * (frames U k).card ≤ (frames U (k+1)).card + 2^k * U.card ^ k :=
      step.trans (Nat.add_le_add_left (Nat.mul_le_mul_left _ cap) _)
    rw [pow_succ U.card (k+1), pow_succ 2 k]
    calc
      _ ≤ ((frames U (k+1)).card + 2^k * U.card^k + 2^k * U.card^k) * U.card :=
        Nat.mul_le_mul_right _ (ih.trans (Nat.add_le_add_right h _))
      _ = _ := by rw [pow_succ]; ring

theorem frame_density {U : Finset F} (size : U.card = 2^d) :
    U.card^d ≤ 4 * (frames U d).card := by
  cases d with
  | zero => simp [frames]
  | succ k =>
    have h := frame_loss U k
    rw [pow_succ] at h
    have half : U.card^k ≤ 2 * (frames U k).card := by
      apply Nat.le_of_mul_le_mul_left (c := 2^k) _ (by positivity)
      rw [pow_succ] at size
      nlinarith only [h, congrArg (fun m => U.card^k * m) size,
        congrArg (fun m => m * (frames U k).card) size]
    have step := frame_step U k
    have last : U.card * (frames U k).card ≤ 2 * (frames U (k+1)).card := by
      rw [pow_succ] at size
      nlinarith only [step, congrArg (fun m => m * (frames U k).card) size]
    rw [pow_succ]
    nlinarith only [last,Nat.mul_le_mul_left U.card half]

end SpanSource

#print axioms SpanSource.frame_grid
#print axioms SpanSource.frame_density
