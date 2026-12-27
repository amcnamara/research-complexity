import Std

/- The domain map for one-hot rows. Each row has a label on every incident
   edge. Unused coordinates of a tuple are arbitrary. I indexes covered
   edges. A pattern picks a color at each such edge. -/
namespace SliceCover

structure Cover (V E I L C : Type) where
  left : E → V
  right : E → V
  edge : I → E
  pick : V → I
  incident : ∀ v, v = left (edge (pick v)) ∨ v = right (edge (pick v))
  color : I → L → C
  dummy : (I → C) → V → E → L
  miss : ∀ p v, color (pick v) (dummy p v (edge (pick v))) ≠ p (pick v)
  clash : ∀ p i, (pick (left (edge i)) = i ∨ pick (right (edge i)) = i) →
    dummy p (left (edge i)) (edge i) ≠ dummy p (right (edge i)) (edge i)

namespace Cover
variable {V E I L C : Type} (G : Cover V E I L C)

def consistent (a : V → E → L) : Prop :=
  ∀ e, a (G.left e) e = a (G.right e) e

def pattern (a : V → E → L) (i : I) : C :=
  G.color i (a (G.left (G.edge i)) (G.edge i))

def fits (p : I → C) (v : V) (a : E → L) : Prop :=
  ∀ i, v = G.left (G.edge i) ∨ v = G.right (G.edge i) →
    G.color i (a (G.edge i)) = p i

open Classical in
noncomputable def fill (p : I → C) (x : V → Option (E → L)) (v : V) : E → L :=
  match x v with
  | none => G.dummy p v
  | some a => if G.fits p v a then a else G.dummy p v

theorem row_cases (p : I → C) (x : V → Option (E → L)) (v : V) :
    (x v = some (G.fill p x v) ∧ G.fits p v (G.fill p x v)) ∨
    G.fill p x v = G.dummy p v := by
  cases h : x v with
  | none => right; simp [fill, h]
  | some a =>
    by_cases ha : G.fits p v a
    · left; simp [fill, h, ha]
    · right; simp [fill, h, ha]

/-- Even two adjacent dummies cannot jointly pass the selected edge test. -/
theorem retained (p : I → C) (x : V → Option (E → L)) (h : G.consistent (G.fill p x))
    (v : V) : x v = some (G.fill p x v) ∧ G.fits p v (G.fill p x v) := by
  rcases G.row_cases p x v with hv | hd
  · exact hv
  exfalso
  let i := G.pick v
  let e := G.edge i
  have eq : G.fill p x (G.left e) e = G.fill p x (G.right e) e := h e
  have miss : G.color i (G.dummy p v e) ≠ p i := G.miss p v
  rcases G.incident v with hl | hr
  · have hl' : G.left e = v := hl.symm
    rw [hl', hd] at eq
    rcases G.row_cases p x (G.right e) with hn | hn
    · apply miss
      rw [eq]
      exact hn.2 i (Or.inr rfl)
    · have bad := G.clash p i (Or.inl (congrArg G.pick hl'))
      change G.dummy p (G.left e) e ≠ G.dummy p (G.right e) e at bad
      rw [hl'] at bad
      rw [hn] at eq
      exact bad eq
  · have hr' : G.right e = v := hr.symm
    rw [hr', hd] at eq
    rcases G.row_cases p x (G.left e) with hn | hn
    · apply miss
      rw [← eq]
      exact hn.2 i (Or.inl rfl)
    · have bad := G.clash p i (Or.inr (congrArg G.pick hr'))
      change G.dummy p (G.left e) e ≠ G.dummy p (G.right e) e at bad
      rw [hr'] at bad
      rw [hn] at eq
      exact bad eq

theorem accepts_iff (p : I → C) (x : V → Option (E → L)) :
    G.consistent (G.fill p x) ↔
      ∃ a, (∀ v, x v = some (a v)) ∧ G.consistent a ∧ p = G.pattern a := by
  constructor
  · intro h
    refine ⟨G.fill p x, fun v => (G.retained p x h v).1, h, ?_⟩
    funext i
    exact ((G.retained p x h (G.left (G.edge i))).2 i (Or.inl rfl)).symm
  · rintro ⟨a, hx, ha, rfl⟩
    have eq : G.fill (G.pattern a) x = a := by
      funext v
      have ok : G.fits (G.pattern a) v (a v) := by
        intro i hi
        rcases hi with rfl | rfl
        · rfl
        · exact congrArg (G.color i) (ha (G.edge i)).symm
      simp [fill, hx, ok]
    rw [eq]
    exact ha

theorem unique_pattern (x : V → Option (E → L)) (p q : I → C)
    (hp : G.consistent (G.fill p x)) (hq : G.consistent (G.fill q x)) : p = q := by
  obtain ⟨a, ha, _, rfl⟩ := (G.accepts_iff p x).mp hp
  obtain ⟨b, hb, _, rfl⟩ := (G.accepts_iff q x).mp hq
  have eq : a = b := funext fun v => Option.some.inj ((ha v).symm.trans (hb v))
  rw [eq]

#print axioms accepts_iff
#print axioms unique_pattern
end Cover
end SliceCover
