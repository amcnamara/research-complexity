import Logs

/-! Two proposals at the label and one reciprocal call at each proposed
neighbor suffice on both signs. Null proposals use the label as a dummy
for the bound. The log of each call includes its own initial observation. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t q a r l : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {V O : Type} {tag : V → E}

def includeOwn (u : E) (L : Log t E) : Log t E := (insert u L.1,L.2)

/-- A semantic condition on an adaptive call. Only the paid addresses
are in the log. Repeating a query cannot make the set larger. -/
structure Call (P : Cuts t E) (tag : V → E) (O : Type) (a q : ℕ) where
  paid : V → Input t E → Log t E
  out : V → Input t E → O
  size : ∀ v x, (paid v x).1.card ≤ a ∧ (paid v x).2.card ≤ q
  replay : ∀ v x y, Matches P (includeOwn (tag v) (paid v x)) x y →
    paid v x = paid v y ∧ out v x = out v y

abbrev Pointer (P : Cuts t E) (tag : V → E) (a q : ℕ) := Call P tag (Option V) a q

def edge (S D : Pointer P tag a q) (x : Input t E) (v w : V) :=
  bit (S.out v x = some w ∧ D.out w x = some v)

variable [Fintype V]

def flux (S D : Pointer P tag a q) (v : V) (x : Input t E) :=
  (∑ w, edge S D x w v) - ∑ w, edge S D x v w

omit [Finite E] in
theorem total_flux (S D : Pointer P tag a q) (x : Input t E) :
    ∑ v, flux S D v x = 0 := by
  unfold flux
  rw [sum_sub_distrib,sum_comm,sub_self]

omit [Finite E] in
theorem same_flux (S D : Pointer P tag a q) {v : V} {x y : Input t E}
    (hs : S.out v x = S.out v y) (hd : D.out v x = D.out v y)
    (hs' : S.out ((D.out v x).getD v) x = S.out ((D.out v x).getD v) y)
    (hd' : D.out ((S.out v x).getD v) x = D.out ((S.out v x).getD v) y) :
    flux S D v x = flux S D v y := by
  unfold flux
  congr 1
  · apply sum_congr rfl; intro w _
    by_cases h : D.out v x = some w
    · simp only [h,Option.getD_some] at hs'
      simp only [edge,hd,hs']
    simp [edge,← hd,h]
  apply sum_congr rfl; intro w _
  by_cases h : S.out v x = some w
  · simp only [h,Option.getD_some] at hd'
    simp only [edge,hs,hd']
  simp [edge,← hs,h]

def join (A B : Log t E) : Log t E := (A.1 ∪ B.1,A.2 ∪ B.2)

omit [Finite E] in
theorem both {A B : Log t E} {x y : Input t E} :
    Matches P (join A B) x y ↔ Matches P A x y ∧ Matches P B x y := by
  simp only [Matches,join,mem_union,or_imp,forall_and]
  tauto

omit [Finite E] in
theorem three {u : E} {A B C : Log t E} {x y : Input t E} :
    Matches P (includeOwn u (join A (join B C))) x y →
      Matches P (includeOwn u A) x y ∧ Matches P (includeOwn u B) x y ∧
      Matches P (includeOwn u C) x y := by
  simp only [Matches,includeOwn,join,mem_insert,mem_union,or_imp,forall_and]
  tauto

def bundle (S D : Pointer P tag a q) (H : Call P tag E l r) (v : V) (x : Input t E) :=
  let i := (D.out v x).getD v
  let j := (S.out v x).getD v
  join (includeOwn (tag v) (join (S.paid v x) (join (D.paid v x) (H.paid v x))))
    (join (includeOwn (tag i) (S.paid i x)) (includeOwn (tag j) (D.paid j x)))

omit [Fintype V] [Finite E] in
theorem bundle_size (S D : Pointer P tag a q) (H : Call P tag E l r) (v : V) (x : Input t E) :
    (bundle S D H v x).1.card ≤ 3+4*a+l ∧ (bundle S D H v x).2.card ≤ 4*q+r := by
  let i := (D.out v x).getD v
  let j := (S.out v x).getD v
  let A := S.paid v x
  let B := D.paid v x
  let C := H.paid v x
  let U := S.paid i x
  let W := D.paid j x
  have h₁ := S.size v x
  have h₂ := D.size v x
  have h₃ := H.size v x
  have h₄ := S.size i x
  have h₅ := D.size j x
  change A.1.card ≤ a ∧ A.2.card ≤ q at h₁
  change B.1.card ≤ a ∧ B.2.card ≤ q at h₂
  change C.1.card ≤ l ∧ C.2.card ≤ r at h₃
  change U.1.card ≤ a ∧ U.2.card ≤ q at h₄
  change W.1.card ≤ a ∧ W.2.card ≤ q at h₅
  constructor
  · refine (card_union_le _ _).trans ?_
    have z := card_insert_le (tag v) (A.1 ∪ (B.1 ∪ C.1))
    have b := card_union_le B.1 C.1
    have c := card_union_le A.1 (B.1 ∪ C.1)
    have d := card_union_le (insert (tag i) U.1) (insert (tag j) W.1)
    have e := card_insert_le (tag i) U.1
    have f := card_insert_le (tag j) W.1
    change (insert (tag v) (A.1 ∪ (B.1 ∪ C.1))).card +
      (insert (tag i) U.1 ∪ insert (tag j) W.1).card ≤ _
    omega
  refine (card_union_le _ _).trans ?_
  have b := card_union_le B.2 C.2
  have c := card_union_le A.2 (B.2 ∪ C.2)
  have d := card_union_le U.2 W.2
  change (A.2 ∪ (B.2 ∪ C.2)).card + (U.2 ∪ W.2).card ≤ _
  omega

omit [Finite E] in
theorem bundle_replay (S D : Pointer P tag a q) (H : Call P tag E l r) (v : V) (x y : Input t E)
    (m : Matches P (bundle S D H v x) x y) :
    bundle S D H v x = bundle S D H v y ∧ flux S D v x = flux S D v y ∧
      H.out v x = H.out v y := by
  obtain ⟨localLog,rest⟩ := both.mp m
  obtain ⟨hs,hd,hh⟩ := three localLog
  obtain ⟨hi,hj⟩ := both.mp rest
  obtain ⟨es,os⟩ := S.replay v x y hs
  obtain ⟨ed,od⟩ := D.replay v x y hd
  obtain ⟨eh,oh⟩ := H.replay v x y hh
  obtain ⟨ei,oi⟩ := S.replay _ x y hi
  obtain ⟨ej,oj⟩ := D.replay _ x y hj
  refine ⟨?_,same_flux S D os od oi oj,oh⟩
  simp only [bundle,es,ed,eh,ei,ej,← os,← od]

theorem endpoint_bound (S D : Pointer P tag a q) (H : Call P tag E l r)
    {ok : Rule t E} (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (zero : ∀ x, ¬ (candidates P ⊥ ok x).Nonempty) (root : V)
    (source : ∀ x, flux S D root x = -1)
    (correct : ∀ v, v ≠ root → ∀ x, flux S D v x ≠ 0 →
      ∀ i, ok (H.out v x) i (x i (P i (H.out v x)))) :
    t < 64*(3+4*a+l+(4*q+r)) := by
  let f (v : V) (x : Input t E) := if v = root then 0 else flux S D v x
  refine log_bound sep miss zero (by omega) (bundle S D H) f H.out
    (bundle_size S D H) ?_ ?_ ?_
  · intro v x y h
    obtain ⟨m,g,z⟩ := bundle_replay S D H v x y h
    exact ⟨m,by simp [f,g],z⟩
  · intro v x nz
    by_cases e : v = root
    · simp [f,e] at nz
    exact correct v e x (by simpa [f,e] using nz)
  intro x
  have e (v : V) : f v x = flux S D v x + if v = root then 1 else 0 := by
    by_cases h : v = root
    · simp [h,f,source x]
    simp [f,h]
  simp only [e,sum_add_distrib,total_flux]
  simp

#print axioms Mobile.endpoint_bound
#print axioms Mobile.same_flux
#print axioms Mobile.bundle_size
end
end Mobile
