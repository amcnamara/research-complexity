import Lists
import SpanTransfer

/-! Transfer on the same row tables and frames as SpanSource.orbit_transfer. -/
noncomputable section
namespace AffineUnion
open SpanSource Finset
open scoped Classical

variable {F Ω : Type} [Field F] [Fintype Ω] {d t n H B : ℕ}

theorem pull_branches (s : Sign F) (p : Ω → ℝ)
    (L : Ω → Fin B → Eqns (Finset (Fin d)) F) (x : Part d t → F) :
    mix p (fun o => accepts s (fun i => restrictCut t (L o i))) x =
      mix p (fun o => accepts s (L o)) (table x) := by
  simp only [mix,accepts,hit,pull_cut]

variable [Fintype F] [CharP F 2]

set_option maxHeartbeats 350000 in
theorem union_transfer (s : Sign F) (ht : 0 < t) (hb : 0 < B) (j : ℕ)
    (fn : Fintype.card F = 2^n) {U : Finset F} (size : U.card = 2^d)
    (Y : Finset (Finset (Fin d) → F)) (cat : Y.card ≤ 2^H)
    (room : H < n * width d t) {p : Ω → ℝ}
    (pos : ∀ o, 0 ≤ p o) (tot : ∑ o, p o = 1)
    (L : Ω → Fin B → Eqns (Finset (Fin d)) F) {α : ℝ}
    (cover : ∀ v ∈ frames U d, ∀ a : F,
      α ≤ mix p (fun o => accepts s (L o)) (powerRow t v a)) :
    ∃ x : Part d t → F, table x ∉ Y ∧
      α - loss j B (4 * ((2^t-1 : ℕ) : ℝ) / 2^d) - (2:ℝ)^H / 2^(n * width d t)
      ≤ mix p (fun o => accepts s (L o)) (table x) := by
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
      α ≤ mix p (fun o => accepts s (fun i => restrictCut t (L o i))) (point blocks v a) := by
    intro v hv a
    rw [pull_branches,table_point]
    exact cover v hv a
  have per (o : Ω) := list_bound s two hu hg (frame_grid U d) dense
    (blocks_bound (d := d) (t := t) (F := F)) (blocks_independent (F := F) (d := d) ht)
    hb (fun i => restrictCut t (L o i)) j
  obtain ⟨x,nz,hx⟩ := outside hg Z sm pos tot
    (fun o => accepts s (fun i => restrictCut t (L o i))) (fun _ => accepts_bounds _ _)
    (fun o => sub_le_iff_le_add'.mp (abs_le.mp (per o)).2) complete
  refine ⟨x,fun hy => nz (mem_filter.mpr ⟨mem_univ _,hy⟩),?_⟩
  rw [pull_branches,dim,size] at hx
  have hZ : (Z.card : ℝ) ≤ 2^H := by exact_mod_cast zcat
  push_cast at hx
  exact le_trans (sub_le_sub_left (div_le_div_of_nonneg_right hZ (by positivity)) _) hx

end AffineUnion

#print axioms AffineUnion.pull_branches
#print axioms AffineUnion.union_transfer
