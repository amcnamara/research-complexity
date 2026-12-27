import RowTail

/-!
Only independent subprojections enter the rare-record estimate.
Splicing still uses complete projections. Imports Khanukov v1.0.1
at 0e8c140844593eb0e6e868521a9842d5d59e494f.
-/
namespace DegreeVolume
open Adaptive Finset
open scoped Classical
noncomputable section
variable {S Z Q : Type} [Fintype S] [Fintype Z] {N T : ℕ}

omit [Fintype Z] in
theorem restrictBlocks (X : S → Word N) (f : S → ℕ × ℕ) (s : S)
    {I J : Finset (Fin N)} (sub : I ⊆ J) :
    (blocks X f s I).card ≤ (blocks X f s J).card := by
  apply le_trans _ (card_image_le (s := blocks X f s J) (f := mask I))
  apply card_le_card
  intro y hy
  obtain ⟨u,hu,rfl⟩ := mem_image.mp hy
  apply mem_image.mpr
  refine ⟨mask J (X u),mem_image.mpr ⟨u,hu,rfl⟩,?_⟩
  funext i
  by_cases h : i ∈ I
  · simp [mask,h,sub h]
  simp [mask,h]

variable {M : Machine Q} {X : S → Word N} {a : S → Path Q}
    {c : S → Paint Z} {A : Finset (Word N)} {w h B D P R δ : ℕ}

theorem allParts (runs : ∀ s, Full M (X s) T (a s))
    (sound : ∀ y b, Full M y T b → y ∈ A) (f : Z → S → ℕ × ℕ)
    (matchCode : ∀ z s u, f z u = f z s →
      Match T z (c s) (c u) (X s) (X u) (a s) (a u))
    (s : S) :
    (∏ z, (blocks X (f z) s (part T N (c s) (a s) z)).card) ≤ A.card := by
  apply productBound (fullPartition (runs s) c)
  · intro y hy
    have witnesses (z : Z) : ∃ u, f z u = f z s ∧
        ∀ i ∈ part T N (c s) (a s) z, y i = X u i := by
      obtain ⟨u,hu,eq⟩ := mem_image.mp (hy z)
      refine ⟨u,(mem_filter.mp hu).2,fun i hi => ?_⟩
      simpa only [mask,if_pos hi] using congrFun eq.symm i
    choose u code copy using witnesses
    exact sound _ _ (splice (fun z => runs (u z))
      (fun z => matchCode z s _ (code z)) (runs s) copy)
  · intro z b hb
    obtain ⟨u,_,rfl⟩ := mem_image.mp hb
    funext i
    simp [mask]

-- The quantity R/P is the guaranteed fraction of independent bits.
theorem fractionTail (runs : ∀ s, Full M (X s) T (a s))
    (sound : ∀ y b, Full M y T b → y ∈ A) (f : Z → S → ℕ × ℕ)
    (small : ∀ z s, (f z s).1 < (part T N (c s) (a s) z).card →
      ∃ I ⊆ part T N (c s) (a s) z,
        R*(part T N (c s) (a s) z).card ≤ P*I.card ∧ Marginal X D I)
    (code : ∀ z s, (f z s).2 < 2^(f z s).1)
    (matchCode : ∀ z s u, f z u = f z s →
      Match T z (c s) (c u) (X s) (X u) (a s) (a u))
    (over : Fintype.card Z * N * 2^δ ≤ 2^w)
    (budget : ∀ s, ∑ z, fee w (part T N (c s) (a s) z).card (f z s).1 ≤ B)
    (cap : R ≤ P) (cat : A.card ≤ 2^h) (gap : P*(h+B) < R*N) :
    Fintype.card S * 2^δ ≤ D := by
  let J := fun z s => part T N (c s) (a s) z
  have pick (z : Z) (s : S) : ∃ I ⊆ J z s, R*(J z s).card ≤ P*I.card ∧
      ((f z s).1 < I.card → Marginal X D I) := by
    by_cases cheap : (f z s).1 < (J z s).card
    · obtain ⟨I,sub,sz,flat⟩ := small z s cheap
      exact ⟨I,sub,sz,fun _ => flat⟩
    exact ⟨J z s,Subset.rfl,Nat.mul_le_mul_right _ cap,fun bad => False.elim (cheap bad)⟩
  choose I sub size flat using pick
  apply le_of_not_gt
  intro many
  obtain ⟨s,good⟩ := choose_good X f I flat code over many
  let U := fun z => blocks X (f z) s (J z s)
  let price := fun z => fee w (J z s).card (f z s).1
  have lower : h+B < ∑ z, (I z s).card := by
    have q := sum_le_sum (s := univ) fun z _ => size z s
    rw [← mul_sum,← mul_sum] at q
    have cover : ∑ z, (J z s).card = N :=
      partitionSum _ (fullPartition (runs s) c)
    rw [cover] at q
    exact lt_of_not_ge fun bad => not_le_of_gt gap
      (q.trans (Nat.mul_le_mul_left _ bad))
  have each (z : Z) : 2^(I z s).card ≤ (U z).card * 2^price z := by
    have more := card_le_card (sub z s)
    apply (good z).trans
    apply Nat.mul_le_mul (restrictBlocks _ _ _ (sub z s))
    apply Nat.pow_le_pow_right (by decide)
    unfold price fee
    split_ifs <;> omega
  have upper := nat_prod_mono univ each
  rw [prod_pow_eq_pow_sum,prod_mul_distrib,prod_pow_eq_pow_sum] at upper
  have vol : (∏ z, (U z).card) ≤ 2^h := (allParts runs sound f matchCode s).trans cat
  apply not_le_of_gt (Nat.pow_lt_pow_right (by decide : 1 < 2) lower)
  rw [pow_add]
  exact upper.trans (Nat.mul_le_mul vol (Nat.pow_le_pow_right (by decide) (budget s)))

end
end DegreeVolume
#print axioms DegreeVolume.restrictBlocks
#print axioms DegreeVolume.allParts
#print axioms DegreeVolume.fractionTail
