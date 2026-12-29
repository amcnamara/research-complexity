import Dense

/- When a "word" is a list of occupied positions, all cross pairs,
   including pairs with different list offsets, must be checked. -/
namespace Bank
open scoped Classical

theorem allPairs {d b D : ℕ} {X : Type} [Fintype X]
    (L R : X → Fin b → Dense.Word d)
    (clique : ∀ x i j, Dense.dot (L x i) (R x j) = 0)
    (u v : X → Fin D → Dense.F)
    (fits : ∀ x y, (∀ i j, Dense.dot (L x i) (R y j) = 0) →
      ∑ k, u x k * v y k = if x = y then 1 else 0) :
    Fintype.card X ≤ (d+1)^(b*b) * D := by
  let e : Fin (b*b) ≃ Fin b × Fin b := finProdFinEquiv.symm
  apply Dense.filterRank (fun x k => L x (e k).1) (fun y k => R y (e k).2)
    (fun x _ => clique x _ _) u v
  intro x y valid
  apply fits
  intro i j
  simpa only [Equiv.apply_symm_apply] using valid (e.symm (i,j))

#print axioms allPairs

/-- On matched lists in one coefficient class the chosen sums do not
    depend on either list. Both contributions vanish separately. -/
theorem freeze {q b : ℕ} {I : Type} [Fintype I]
    (count : Fintype.card I = 3*b)
    (u v : Fin q → ZMod 3) (L R : I → Fin q → ZMod 3)
    (sameL : ∀ i, L i = u) (sameR : ∀ i, R i = v) :
    (∑ i, L i) + (∑ i, R i) = 0 := by
  ext j
  simp [Finset.sum_apply, sameL, sameR, count, nsmul_eq_mul, show (3 : ZMod 3) = 0 by decide]

#print axioms freeze
end Bank
