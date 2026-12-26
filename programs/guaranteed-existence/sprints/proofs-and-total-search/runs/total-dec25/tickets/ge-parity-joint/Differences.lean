import Restricted

/-! A nonzero signed sum need not be nonzero on a whole cylinder.
Take a row difference there and insist on failures away from that row. -/
namespace Joint
open Residual Extra GroupsBound Finset
open scoped Classical
noncomputable section
variable {t d k : ℕ} {w : Tag t} {Z : List (Tag t)} {S : Group t} {x y : Input t}
variable {I : Type}

def patch (A : Group t) (x y : Input t) : Input t :=
  (fun i => if i ∈ A then y.1 i else x.1 i, fun i => if i ∈ A then y.2 i else x.2 i)

theorem at_patch (A : Group t) (x y : Input t) (u : Tag t) (i : Fin t) :
    readAt (patch A x y) u i = if i ∈ A then readAt y u i else readAt x u i := by
  by_cases e : i ∈ A <;> simp [readAt,patch,e]

theorem patch_fixed {z : Input t} (p : Fixed w Z S x y) (q : Fixed w Z S x z)
    (A : Group t) : Fixed w Z S x (patch A y z) := by
  have atTag (u : Tag t) (a : readAt x u = readAt y u) (b : readAt x u = readAt z u) :
      readAt x u = readAt (patch A y z) u := by
    funext i; rw [at_patch,← a,← b,ite_self]
  refine ⟨⟨atTag _ p.1.1 q.1.1,fun u hu => atTag _ (p.1.2 u hu) (q.1.2 u hu)⟩,?_⟩
  intro i hi
  simp [patch,← p.2 i hi,← q.2 i hi]

/-- Take one step across the nonzero boundary by replacing rows in sequence. -/
theorem crossing (f : Input t → ℤ) (nz : f x ≠ 0) (p : Fixed w Z S x y)
    (zero : f y = 0) :
    ∃ i, ∃ z, Fixed w Z S x z ∧ f z ≠ 0 ∧ f (patch {i} z y) = 0 := by
  by_contra none
  have all (A : Group t) : f (patch A x y) ≠ 0 := by
    induction A using Finset.induction_on with
    | empty => simpa [patch] using nz
    | @insert i A _ ih =>
      have e : patch (insert i A) x y = patch {i} (patch A x y) y := by
        apply Prod.ext <;> funext j <;> by_cases h : j = i <;> simp [patch,h]
      rw [e]
      exact fun h => none ⟨i,_,patch_fixed (self_fixed ..) p A,ih,h⟩
  exact (all univ) (by simpa [patch] using zero)

def Limited (w : Tag t) (Z : List (Tag t)) (S : Group t) (x : Input t)
    (d : ℕ) (g : I → Input t → ℤ) :=
  ∀ l, ∃ T : Group t, T.card ≤ d ∧ ∀ y z, Fixed w Z S x y → Fixed w Z S x z →
    Rows T y z → g l y = g l z

def delta (i : Fin t) (y : Input t) (g : I → Input t → ℤ) (l : I) (a : Input t) :=
  g l a - g l (patch {i} a y)

theorem reduce {g : I → Input t → ℤ} {z : Input t}
    (small : Limited w Z S x d g) (p : Fixed w Z S x y) (q : Fixed w Z S x z) (i : Fin t) :
    Limited w Z (insert i S) z (d-1) (delta i y g) := by
  intro l
  obtain ⟨T,size,seen⟩ := small l
  have sub {a : Input t} (h : Fixed w Z (insert i S) z a) : Fixed w Z S x a :=
    q.trans ⟨h.1,fun j hj => h.2 j (mem_insert_of_mem hj)⟩
  by_cases e : i ∈ T
  · refine ⟨T.erase i,by rw [card_erase_of_mem e]; omega,?_⟩
    intro a b ha hb eq
    have r : Rows T a b := by
      intro j hj
      by_cases ji : j = i
      · subst j
        exact (ha.2 _ (mem_insert_self ..)).symm.trans (hb.2 _ (mem_insert_self ..))
      exact eq _ (mem_erase.mpr ⟨ji,hj⟩)
    unfold delta
    rw [seen a b (sub ha) (sub hb) r]
    congr 1
    exact seen _ _ (patch_fixed (sub ha) p _) (patch_fixed (sub hb) p _)
      (fun j hj => by simp [patch,r j hj])
  have vanish (a : Input t) (h : Fixed w Z (insert i S) z a) : delta i y g l a = 0 := by
    apply sub_eq_zero.mpr
    apply seen a _ (sub h) (patch_fixed (sub h) p _)
    intro j hj
    have ne : j ≠ i := fun h => e (h ▸ hj)
    simp [patch,ne]
  exact ⟨∅,by simp,fun a b ha hb _ => (vanish a ha).trans (vanish b hb).symm⟩

theorem signed_avoid [Fintype I] (C : Finset (Tag t)) (out : ∀ u ∈ C, u ∉ hull w Z)
    (g : I → Input t → ℤ) (limited : Limited w Z S x d g) (nz : (∑ l, g l x) ≠ 0)
    (room : k + d + S.card + Z.length + 1 ≤ t) (small : C.card * 3^k < 4^k) :
    ∃ y, Fixed w Z S x y ∧ (∑ l, g l y) ≠ 0 ∧ ∀ u ∈ C, ¬ Off S y u := by
  induction d using Nat.strong_induction_on generalizing g x S with
  | h d ih =>
    obtain ⟨y,p,bad⟩ := off_avoid (S := S) x C out (by omega) small
    by_cases hy : (∑ l, g l y) ≠ 0
    · exact ⟨y,p,hy,bad⟩
    obtain ⟨i,z,q,hz,zero⟩ := crossing (fun a => ∑ l, g l a) nz p (not_ne_iff.mp hy)
    have pos : 0 < d := by
      by_contra! le
      apply hz
      refine (sum_congr rfl ?_).trans zero
      intro l _
      obtain ⟨T,size,seen⟩ := limited l
      have e := card_eq_zero.mp (show T.card = 0 by omega)
      exact seen _ _ q (patch_fixed q p {i}) (by simp [Rows,e])
    have step : (∑ l, delta i y g l z) ≠ 0 := by
      simp only [delta,sum_sub_distrib,zero,sub_zero,hz,ne_eq,not_false_eq_true]
    obtain ⟨a,h,ne,fail⟩ := ih (d-1) (by omega) _ (reduce limited p q i) step
      (by have := card_insert_le i S; omega)
    have back : Fixed w Z S x a := q.trans ⟨h.1,fun j hj => h.2 j (mem_insert_of_mem hj)⟩
    by_cases left : (∑ l, g l a) ≠ 0
    · exact ⟨a,back,left,fun u hu v => fail u hu (fun j hj =>
        v j (fun he => hj (mem_insert_of_mem he)))⟩
    refine ⟨patch {i} a y,patch_fixed back p {i},?_,?_⟩
    · intro e
      exact ne (by simp only [delta,sum_sub_distrib,not_ne_iff.mp left,e,sub_self])
    intro u hu hv
    apply fail u hu
    intro j hj
    simp only [mem_insert,not_or] at hj
    simpa [at_patch,hj.1] using hv j hj.2

#print axioms Joint.signed_avoid
end
end Joint
