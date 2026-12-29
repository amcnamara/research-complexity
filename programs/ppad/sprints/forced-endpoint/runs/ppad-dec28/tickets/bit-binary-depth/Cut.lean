import Score

namespace BinaryDepth
open Finset HiddenRows

theorem firstFew (A : Times) (c : ℕ) (pos : 0 < c) (le : c ≤ A.card) :
    ∃ u ∈ A, (A.filter fun z => z ≤ u).card = c := by
  induction A using Finset.strongInductionOn with
  | _ A ih =>
    obtain ⟨x,hx,high⟩ := exists_max_image A id (card_pos.mp (pos.trans_le le))
    change ∀ z ∈ A, z ≤ x at high
    by_cases e : c = A.card
    · exact ⟨x,hx,by rw [filter_true_of_mem high,e]⟩
    have less : c ≤ (A.erase x).card := by rw [card_erase_of_mem hx]; omega
    obtain ⟨u,hu,eq⟩ := ih (A.erase x) (erase_ssubset hx) less
    obtain ⟨ne,mem⟩ := mem_erase.mp hu
    have ux : u < x := lt_of_le_of_ne (high u mem) ne
    refine ⟨u,mem,?_⟩
    rw [← eq]
    congr 1
    ext z
    simp only [mem_filter,mem_erase]
    exact ⟨fun h => ⟨⟨(lt_of_le_of_lt h.2 ux).ne,h.1⟩,h.2⟩,fun h => ⟨h.1.2,h.2⟩⟩

open scoped Classical
noncomputable def bad (n : ℕ) (l : Log) (p t : ℕ) :=
  (range n).filter fun i => ∀ d ∈ (Icc 1 p : Times), sig l i d ≠ sig l i t

theorem countBad (n : ℕ) (l : Log) {A B : Times} {u : ℕ} (incl : B ⊆ Icc 1 u) :
    ∑ t ∈ A, (bad n l u t).card ≤ misses n l A B := by
  unfold misses miss bad
  simp only [card_filter]
  rw [sum_comm]
  refine sum_le_sum fun i _ => sum_le_sum fun t _ => ?_
  split
  next h => rw [if_pos (fun z hz => h z (incl hz))]
  next => omega

theorem cut {n b : ℕ} (nb : n = 8*b) (pb : 0 < b)
    {l : Log} {A : Times} (big : 2 ≤ A.card) (pos : ∀ t ∈ A, 1 ≤ t) (opt : best n l A) :
    ∃ u ∈ A, ∃ G ⊆ A, G.Nonempty ∧ score n l A - 4*n ≤ score n l G ∧
      ∀ t ∈ G, u < t ∧ (bad n l u t).card ≤ 2*b := by
  obtain ⟨u,hu,mid⟩ := firstFew A ((A.card+1)/2) (by omega) (by omega)
  let B := A.filter fun z => z ≤ u
  let C := A \ B
  change B.card = _ at mid
  have incl : B ⊆ Icc 1 u := by
    intro t ht
    obtain ⟨h,e⟩ := mem_filter.mp ht
    exact mem_Icc.mpr ⟨pos t h,e⟩
  let G := C.filter fun t => (bad n l u t).card ≤ 2*b
  have sub : B ⊆ A := filter_subset _ _
  have right : C ⊆ A := sdiff_subset
  have keep : G ⊆ C := filter_subset _ _
  have ne : A.Nonempty := card_pos.mp (by omega)
  have up := missBound opt sub ne (by omega)
  have lo : (C \ G).card * (2*b) ≤ misses n l A B := by
    have step : ∀ t ∈ C \ G, 2*b ≤ (bad n l u t).card := by
      intro t ht
      obtain ⟨mem,out⟩ := mem_sdiff.mp ht
      exact Nat.le_of_not_lt fun h => out (mem_filter.mpr ⟨mem,h.le⟩)
    have S := sum_le_sum step
    rw [sum_const, smul_eq_mul] at S
    exact S.trans ((sum_le_sum_of_subset (sdiff_subset.trans right)).trans (countBad n l incl))
  have small : 8*(C \ G).card ≤ A.card := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < 8*b by omega)
    rw [← nb, Nat.mul_comm A.card]
    refine le_trans ?_ up
    rw [nb] at lo ⊢
    convert Nat.mul_le_mul_left 32 lo using 1
    ring
  have count : C.card + B.card = A.card := card_sdiff_add_card_eq_card sub
  have lost := card_sdiff_add_card_eq_card keep
  have enough : A.card ≤ 4*G.card := by omega
  have gne : G.Nonempty := card_pos.mp (by omega)
  refine ⟨u,hu,G,keep.trans right,gne,remaining opt (keep.trans right) gne enough,?_⟩
  intro t ht
  obtain ⟨hc,bd⟩ := mem_filter.mp ht
  obtain ⟨ha,notB⟩ := mem_sdiff.mp hc
  exact ⟨Nat.lt_of_not_ge (fun le => notB (mem_filter.mpr ⟨ha,le⟩)),bd⟩

#print axioms cut
end BinaryDepth
