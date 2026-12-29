import Mathlib.Tactic

/- A chain is represented here by the set of its distinct NOT-input words.
   A missing pair excludes a loss with only that earlier gain. -/
namespace LiftThree.MissingPairs

variable {I : Type*} [LinearOrder I]
abbrev Word (I : Type*) := I → Bool

def erase (x : Word I) (a : I) : Word I := fun h => if h = a then false else x h

def missing (S : Set (Word I)) (i j : I) : Prop :=
  i < j ∧ ∀ y ∈ S, ∀ z ∈ S, y i = false → z i = true →
    (∀ h, h < i → y h = z h) →
    (∀ h, h < j → h ≠ i → z h = true → y h = true) →
    y j = true → z j = false → False

def safe (S : Set (Word I)) (x : Word I) (a : I) : Prop :=
  x a = true ∧ ∀ y ∈ S, y a = false → (∀ h, h < a → y h = x h) →
    (∀ h, h ≠ a → x h = true → y h = true) → False

theorem charge {S : Set (Word I)} {x : Word I} {i j : I}
    (bad : missing S i j) (xi : x i = true) (xj : x j = true) :
    safe S x i ∨ safe S x j := by
  by_cases split : ∃ z ∈ S, z j = false ∧ ∀ h, h < j → z h = x h
  · obtain ⟨z, hz, zj, before⟩ := split
    left
    refine ⟨xi, ?_⟩
    intro y hy yi eq gain
    exact bad.2 y hy z hz yi ((before i bad.1).trans xi)
      (fun h hi => (eq h hi).trans (before h (hi.trans bad.1)).symm)
      (fun h hj ne ht => gain h ne ((before h hj).symm.trans ht))
      (gain j bad.1.ne' xj) zj
  · right
    exact ⟨xj, fun y hy yj eq _ => split ⟨y, hy, yj, eq⟩⟩

theorem outside {S : Set (Word I)} {x : Word I} {a : I} (hx : safe S x a) :
    erase x a ∉ S := by
  intro hy
  exact hx.2 _ hy (by simp [erase]) (fun h lt => by simp [erase, lt.ne])
    (fun h ne ht => by simp [erase, ne, ht])

theorem earlier {S : Set (Word I)} {x y : Word I} {a b : I}
    (hx : safe S x a) (hy : y ∈ S) (lt : a < b) (e : erase x a = erase y b) :
    False := by
  have ya : y a = false := by simpa [erase, lt.ne] using (congrFun e a).symm
  apply hx.2 y hy ya
  · intro h ha
    simpa [erase, ha.ne, (ha.trans lt).ne] using (congrFun e h).symm
  · intro h ne ht
    have t : erase y b h = true := by rw [← e]; simp [erase, ne, ht]
    unfold erase at t
    split at t
    · contradiction
    · exact t

theorem unique {S : Set (Word I)} {x y : Word I} {a b : I}
    (sx : x ∈ S) (sy : y ∈ S) (hx : safe S x a) (hy : safe S y b)
    (e : erase x a = erase y b) : a = b ∧ x = y := by
  rcases lt_trichotomy a b with lt | eq | gt
  · exact (earlier hx sy lt e).elim
  · subst b
    refine ⟨rfl, ?_⟩
    funext h
    by_cases same : h = a
    · subst h
      exact hx.1.trans hy.1.symm
    · simpa [erase, same] using congrFun e h
  · exact (earlier hy sx gt e.symm).elim

/-- At most one charged bit per outside word. The matching is used
    only to count distinct charged bits at a given input. -/
theorem mass [Fintype I] (S : Set (Word I)) (C : Finset (Word I × I))
    (ok : ∀ p ∈ C, p.1 ∈ S ∧ safe S p.1 p.2) :
    C.card + Nat.card S ≤ 2 ^ Fintype.card I := by
  classical
  let f := fun p : Word I × I => erase p.1 p.2
  let T : Finset (Word I) := S.toFinset
  have inj : Set.InjOn f (C : Set (Word I × I)) := by
    intro p hp q hq e
    obtain ⟨a,b⟩ := unique (ok p hp).1 (ok q hq).1 (ok p hp).2 (ok q hq).2 e
    exact Prod.ext b a
  have disj : Disjoint (C.image f) T := by
    apply Finset.disjoint_left.mpr
    intro y hy h
    obtain ⟨p,hp,rfl⟩ := Finset.mem_image.mp hy
    exact outside (ok p hp).2 (by simpa [T,f] using h)
  have bd := Finset.card_le_univ (C.image f ∪ T)
  rw [Finset.card_union_of_disjoint disj, Finset.card_image_of_injOn inj] at bd
  simpa [T,Word,Fintype.card_fun,Nat.card_eq_fintype_card] using bd

/-- A second-moment estimate in normalized units. -/
theorem cost {r d z : ℝ} (dpos : 0 ≤ d)
    (massBound : z + d ≤ 1) (variance : (4*z-r*d)^2 ≤ 3*r*d) : (r+1)*d ≤ 10 := by
  by_contra! h
  have hz : 4*z - r*d < -6 := by nlinarith
  nlinarith [sq_nonneg (4*z-r*d+6)]

#print axioms charge
#print axioms outside
#print axioms earlier
#print axioms unique
#print axioms mass
#print axioms cost
end LiftThree.MissingPairs
