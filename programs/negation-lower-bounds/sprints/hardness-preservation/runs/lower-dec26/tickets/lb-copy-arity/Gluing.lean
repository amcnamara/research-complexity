import Std

/- Legality and certificates in (5) to (7). The first symbol can be
   a permutation; it is not determined by one prescribed image.
   Lists of coordinates can repeat positions and overcharge memory. -/
namespace Probe

variable {I A B Z : Type}
abbrev Word (I A : Type) := I → A
def fixes (T : List I) (x y : Word I A) := ∀ i ∈ T, x i = y i

structure Rules (I A B Z : Type) (k : Nat) where
  eval : A → B → Z
  preimage : A → Z → B
  undo : ∀ a b, preimage a (eval a b) = b
  fill : ∀ a z, eval a (preimage a z) = z
  realize : B → Z → A
  correct : ∀ b z, eval (realize b z) b = z
  legal : List I → Word I Z → Prop
  shrink : ∀ {S T z}, legal T z → (∀ i ∈ S, i ∈ T) → legal S z
  extend : ∀ {S z}, legal S z → ∀ (T : List I), (∀ i ∈ S, i ∈ T) →
    T.length ≤ 32*k → ∃ w, fixes S w z ∧ legal T w

variable {k : Nat} (G : Rules I A B Z k)

def colors (x : Word I A) (y : Word I B) : Word I Z := fun i => G.eval (x i) (y i)

def joint (P : Word I A → Prop) (Q : Word I B → Prop) (budget : Nat) : Prop :=
  ∃ (T : List I) (a : Word I A) (b : Word I B), T.length ≤ budget ∧
    G.legal T (colors G a b) ∧ (∀ x, fixes T x a → P x) ∧ (∀ y, fixes T y b → Q y)

/-- Only the first probe is assumed legal. The second can depend on
    the other word. The prescribed first symbols are explicitly kept. -/
theorem combine (U V : List I) (a : Word I A) (b : Word I B)
    (P : Word I A → Prop) (Q : Word I B → Prop)
    (hu : U.length ≤ k) (hv : V.length ≤ k) (ok : G.legal U (colors G a b))
    (left : ∀ x, fixes U x a → P x) (right : ∀ y, fixes V y b → Q y) :
    joint G P Q (2*k) := by
  classical
  obtain ⟨w, old, law⟩ := G.extend ok (U ++ V) (fun i h => by simp [h]) (by
    rw [List.length_append]; omega)
  let a' : Word I A := fun i => if i ∈ U then a i else G.realize (b i) (w i)
  have same : colors G a' b = w := by
    funext i
    by_cases h : i ∈ U
    · simp only [colors, a', if_pos h]; exact (old i h).symm
    · simp only [colors, a', if_neg h]; exact G.correct _ _
  refine ⟨U ++ V, a', b, by rw [List.length_append]; omega, same.symm ▸ law, ?_, ?_⟩
  · intro x hx
    apply left
    intro i hi
    rw [hx i (by simp [hi])]
    simp [a', hi]
  · intro y hy
    exact right y fun i hi => hy i (by simp [hi])

/-- Thus a blocked crossing forces the individual probe to fail, even
    with a larger previously held domain T. -/
theorem blocked (T U V : List I) (a : Word I A) (b : Word I B)
    (P : Word I A → Prop) (Q : Word I B → Prop)
    (hu : U.length ≤ k) (hv : V.length ≤ k)
    (left : ∀ x, fixes U x a → P x) (right : ∀ y, fixes V y b → Q y)
    (none : ¬joint G P Q (2*k)) :
    ¬G.legal (T ++ U) (colors G a b) ∧ ¬G.legal (T ++ V) (colors G a b) := by
  constructor
  · intro law
    exact none (combine G U V a b P Q hu hv
      (G.shrink law (fun i hi => by simp [hi])) left right)
  · intro law
    classical
    have v := G.shrink (S := V) law (fun i hi => by simp [hi])
    obtain ⟨w, old, ok⟩ := G.extend v (V ++ U) (fun i h => by simp [h]) (by
      rw [List.length_append]; omega)
    let b' : Word I B := fun i => G.preimage (a i) (w i)
    have same : colors G a b' = w := funext fun _ => G.fill _ _
    apply none
    refine ⟨V ++ U, a, b', by rw [List.length_append]; omega, same.symm ▸ ok, ?_, ?_⟩
    · intro x hx
      exact left x fun i hi => hx i (by simp [hi])
    · intro y hy
      apply right
      intro i hi
      rw [hy i (by simp [hi])]
      exact (congrArg (G.preimage (a i)) (old i hi)).trans (G.undo _ _)

/-- Return from the local tree. Each first-side witness supplies two
    certificates. The second-side witness can cross either child. -/
theorem returnEarlier (P : Word I A → Prop) (Q : Word I B → Prop)
    (high : Bool → Nat → Word I A → Prop) (low : Bool → Nat → Word I B → Prop)
    (jointLeaf : joint G P Q (16*k))
    (step : ∀ a, P a → ∃ (s : Bool → Nat) (U : Bool → List I),
      (∀ i, (U i).length ≤ k ∧ ∀ x, fixes (U i) x a → high i (s i) x) ∧
      ∀ b, Q b → ∃ (i : Bool) (V : List I), V.length ≤ k ∧
        ∀ y, fixes V y b → low i (s i) y) :
    ∃ i s, joint G (high i s) (low i s) (2*k) := by
  obtain ⟨T, a, b, space, lawful, hP, hQ⟩ := jointLeaf
  obtain ⟨s, U, h, respond⟩ := step a (hP a (fun _ _ => rfl))
  let R := T ++ U false ++ U true
  have room : R.length ≤ 32*k := by
    have f := (h false).1
    have t := (h true).1
    simp only [R, List.length_append]; omega
  obtain ⟨w, old, ok⟩ := G.extend lawful R (fun i hi => by simp [R, hi]) room
  let b' : Word I B := fun i => G.preimage (a i) (w i)
  have same : colors G a b' = w := funext fun _ => G.fill _ _
  have fixesB : fixes T b' b := fun i hi =>
    (congrArg (G.preimage (a i)) (old i hi)).trans (G.undo _ _)
  obtain ⟨i, V, v, cert⟩ := respond b' (hQ _ fixesB)
  have kept : G.legal (U i) (colors G a b') := by
    rw [same]
    apply G.shrink ok
    intro j hj
    cases i <;> simp [R, hj]
  exact ⟨i, s i, combine G _ _ a b' _ _ (h i).1 v kept (h i).2 cert⟩

#print axioms combine
#print axioms blocked
#print axioms returnEarlier
end Probe
