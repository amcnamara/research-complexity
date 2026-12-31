import Std

/- Independent finite part of the local support test.
   X lists points, B and S are scores at the center and in a test direction.
   P j scores the same points at positive steps tending to zero.
   The scalar order and the two elementary affine comparisons are parameters.
   No derivative, fixed maximizing branch or differentiability is assumed. -/
namespace WinnerRay

variable {X F : Type} [LE F]

private theorem eventualList (ys : List X) (p : Nat → X → Prop)
    (h : ∀ y ∈ ys, ∃ N, ∀ j ≥ N, p j y) :
    ∃ N, ∀ j ≥ N, ∀ y ∈ ys, p j y := by
  induction ys with
  | nil => exact ⟨0, fun _ _ _ hy => by cases hy⟩
  | cons y ys ih =>
    obtain ⟨k, hk⟩ := h y (by simp)
    obtain ⟨l, hl⟩ := ih (fun z hz => h z (by simp [hz]))
    refine ⟨max k l, ?_⟩
    intro j hj z hz
    rcases List.mem_cons.mp hz with rfl | hz
    · exact hk j (by omega)
    · exact hl j (by omega) z hz

structure Ray (B S : X → F) (P : Nat → X → F) : Prop where
  gap : ∀ x y, ¬ B x ≤ B y → ∃ N, ∀ j ≥ N, ¬ P j x ≤ P j y
  tie : ∀ x y, B x = B y → ¬ S x ≤ S y → ∃ N, ∀ j ≥ N, ¬ P j x ≤ P j y

/-- At each step an arbitrary point on the second list may supply the comparison. -/
def Covered (P : Nat → X → F) (xs ys : List X) : Prop :=
  ∃ N, ∀ j ≥ N, ∀ x ∈ xs, ∃ y ∈ ys, P j x ≤ P j y

/-- For each tied point on the first list some tied point on the other list
    scores at least as well in the chosen direction. -/
theorem matchTie (anti : ∀ a b : F, a ≤ b → b ≤ a → a = b)
    {B S : X → F} {P : Nat → X → F} (ray : Ray B S P)
    {xs ys : List X} {H : F} (cap : ∀ y ∈ ys, B y ≤ H)
    (cover : Covered P xs ys) {x : X} (hx : x ∈ xs) (win : B x = H) :
    ∃ y ∈ ys, B y = H ∧ S x ≤ S y := by
  apply Classical.byContradiction
  intro noMatch
  have lose : ∀ y ∈ ys, ∃ N, ∀ j ≥ N, ¬ P j x ≤ P j y := by
    intro y hy
    by_cases h : B x ≤ B y
    · have eq := anti _ _ h (win.symm ▸ cap y hy : B y ≤ B x)
      exact ray.tie x y eq (fun hxy => noMatch ⟨y, hy, eq.symm.trans win, hxy⟩)
    · exact ray.gap x y h
  obtain ⟨k, hk⟩ := eventualList ys (fun j y => ¬ P j x ≤ P j y) lose
  obtain ⟨l, hl⟩ := cover
  obtain ⟨y, hy, hxy⟩ := hl (max k l) (by omega) x hx
  exact hk (max k l) (by omega) y hy hxy

def Top (B S : X → F) (xs : List X) (H u : F) : Prop :=
  (∀ x ∈ xs, B x ≤ H) ∧
  (∃ x ∈ xs, B x = H ∧ S x = u) ∧
  (∀ x ∈ xs, B x = H → S x ≤ u)

/-- The two directional maxima over the tied sets agree. Apply for every
    direction, with lists generating the two polytopes R and U + Q. -/
theorem sameFaceSupport (anti : ∀ a b : F, a ≤ b → b ≤ a → a = b)
    (trans : ∀ a b c : F, a ≤ b → b ≤ c → a ≤ c)
    {B S : X → F} {P : Nat → X → F} (ray : Ray B S P)
    {xs ys : List X} (fwd : Covered P xs ys) (rev : Covered P ys xs)
    {H u v : F} (tx : Top B S xs H u) (ty : Top B S ys H v) : u = v := by
  obtain ⟨x, hx, bx, sx⟩ := tx.2.1
  obtain ⟨y, hy, by', sy⟩ := ty.2.1
  obtain ⟨z, hz, bz, xz⟩ := matchTie anti ray ty.1 fwd hx bx
  obtain ⟨w, hw, bw, yw⟩ := matchTie anti ray tx.1 rev hy by'
  apply anti
  · rw [← sx]
    exact trans _ _ _ xz (ty.2.2 z hz bz)
  · rw [← sy]
    exact trans _ _ _ yw (tx.2.2 w hw bw)

#print axioms matchTie
#print axioms sameFaceSupport
end WinnerRay
