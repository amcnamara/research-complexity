import Mixtures
import Rows
import Frames
import Mathlib.Data.Finset.Powerset

/-! A mixture of affine cuts on full row tables, evaluated on the given
ordered-frame orbit of a single field polynomial and its scalar multiples. -/
noncomputable section
namespace SpanSource
open Finset
open scoped Classical

variable {F : Type} [Field F] {t d n H : ℕ}

def width (d t : ℕ) := ∑ i ∈ range (t+1), d.choose i

lemma card_part (d t : ℕ) : Fintype.card (Part d t) = width d t := by
  let S : Finset (Finset (Fin d)) := univ.filter (fun J => J.card ≤ t)
  have onto : Set.MapsTo (@Finset.card (Fin d)) (↑S) (↑(range (t+1))) :=
    by
      intro J hJ
      change J ∈ S at hJ
      change J.card ∈ range (t+1)
      exact mem_range.mpr (Nat.lt_succ_of_le (mem_filter.mp hJ).2)
  have count : Fintype.card (Part d t) = S.card :=
    Fintype.card_of_subtype S (fun J => by simp [S])
  unfold width
  rw [count,card_eq_sum_card_fiberwise onto]
  refine sum_congr rfl ?_
  intro i hi
  have fiber : S.filter (fun a => a.card = i) = powersetCard i univ := by
    ext a
    simp only [S,mem_filter,mem_univ,true_and,mem_powersetCard,subset_univ]
    have hi' := mem_range.mp hi
    omega
  rw [fiber,card_powersetCard,card_univ,Fintype.card_fin]

def pull (t : ℕ) (w : Finset (Fin d) → F) (J : Part d t) :=
  ∑ R, if J.val ⊆ R then w R else 0

theorem pull_dot (w : Finset (Fin d) → F) (x : Part d t → F) :
    dot (pull t w) x = dot w (table x) := by
  simp only [dot,table,pull,mul_sum,sum_mul,ite_mul,mul_ite,zero_mul,mul_zero]
  rw [sum_comm]

def restrictCut (t : ℕ) (L : List ((Finset (Fin d) → F) × Bool)) :=
  L.map (fun p => (pull t p.1,p.2))

theorem pull_cut (s : Sign F) (L : List ((Finset (Fin d) → F) × Bool)) (x : Part d t → F) :
    cut s (restrictCut t L) x = cut s L (table x) := by
  induction L with
  | nil => rfl
  | cons p L ih =>
    rcases p with ⟨w,b⟩
    simp only [restrictCut,List.map_cons,cut,parity,pull_dot]
    rw [← ih]
    rfl

variable {Ω : Type} [Fintype Ω]

theorem pull_mix (s : Sign F) (p : Ω → ℝ) (L : Ω → List ((Finset (Fin d) → F) × Bool))
    (x : Part d t → F) :
    mix p (fun o => cut s (restrictCut t (L o))) x =
      mix p (fun o => cut s (L o)) (table x) := by
  simp only [mix,pull_cut]

variable [Fintype F] [CharP F 2]

set_option maxHeartbeats 250000 in
theorem orbit_transfer (s : Sign F) (ht : 0 < t)
    (fn : Fintype.card F = 2^n) {U : Finset F} (size : U.card = 2^d)
    (Y : Finset (Finset (Fin d) → F)) (cat : Y.card ≤ 2^H)
    (room : H < n * width d t) {p : Ω → ℝ}
    (pos : ∀ o, 0 ≤ p o) (tot : ∑ o, p o = 1)
    (L : Ω → List ((Finset (Fin d) → F) × Bool)) {α : ℝ}
    (cover : ∀ v ∈ frames U d, ∀ a : F, α ≤ mix p (fun o => cut s (L o)) (powerRow t v a)) :
    ∃ x : Part d t → F, table x ∉ Y ∧
      α - 4 * ((2^t-1 : ℕ) : ℝ) / 2^d - (2:ℝ)^H / 2^(n * width d t)
      ≤ mix p (fun o => cut s (L o)) (table x) := by
  have two : (2 : F) = 0 := by simpa using CharP.cast_eq_zero F 2
  have hu : U.Nonempty := card_pos.mp (by rw [size]; positivity)
  have dense := frame_density (d := d) size
  have hg : (frames U d).Nonempty := by
    have h : 0 < U.card^d := pow_pos (card_pos.mpr hu) d
    apply card_pos.mp
    omega
  letI : DecidableEq (Part d t) := fun _ _ => Classical.propDecidable _
  let Z : Finset (Part d t → F) := univ.filter (fun x => table x ∈ Y)
  have zcat : Z.card ≤ 2^H := by
    apply le_trans _ cat
    exact card_le_card_of_injOn table (fun x hx => (mem_filter.mp hx).2) table_inj.injOn
  have dim : Fintype.card (Part d t → F) = 2^(n * width d t) := by
    rw [Fintype.card_fun,fn,card_part,pow_mul]
  have sm : Z.card < Fintype.card (Part d t → F) := by
    rw [dim]
    exact zcat.trans_lt (Nat.pow_lt_pow_right (by decide) room)
  have complete : ∀ v ∈ frames U d, ∀ a : F,
      α ≤ mix p (fun o => cut s (restrictCut t (L o))) (point blocks v a) := by
    intro v hv a
    rw [pull_mix,table_point]
    exact cover v hv a
  obtain ⟨x,nz,hx⟩ := fixedWord (G := frames U d) (P := blocks (d := d) (t := t) (F := F))
    (I := Part d t) (e := 2^t-1) (α := α) s two hu hg (frame_grid U d) dense
    (blocks_bound (d := d) (t := t) (F := F)) (blocks_independent (F := F) (d := d) ht) Z sm pos tot (fun o => restrictCut t (L o)) complete
  refine ⟨x,fun hy => nz (mem_filter.mpr ⟨mem_univ _,hy⟩),?_⟩
  rw [pull_mix,dim,size] at hx
  have hZ : (Z.card : ℝ) ≤ 2^H := by exact_mod_cast zcat
  push_cast at hx
  exact le_trans (sub_le_sub_left (div_le_div_of_nonneg_right hZ (by positivity)) _) hx

end SpanSource

#print axioms SpanSource.card_part
#print axioms SpanSource.pull_mix
#print axioms SpanSource.orbit_transfer
