import Std

/- One printed occurrence of each parameter. The core has a distinguished
   start activity and an arrival tag. Its maps may inspect arbitrary copies
   of the same parameter vector. This lemma also treats incorrect padding. -/
namespace SingleCopy

structure Core (X R : Type) where
  blank : R
  S : R → X → X
  P : R → X → X
  start : X → Bool
  tag : X → Bool
  clear : ∀ r x, start (S r x) = false
  setTag : ∀ r x, tag (S r x) = start x
  -- The old event tests still run on pairs using different parameters.
  -- On a clean active start the forward move ignores the parameter.
  clean : ∀ a b x y, S a x = y → P b y = x → start x = true → ∀ c, S c x = y

namespace Core
variable {X R : Type} (c : Core X R)

abbrev Pad := Bool × Bool
abbrev off : Pad := (false, false)

def expected (d : R) (x : X) := if c.start x then c.blank else d

def fwd (d : R) (x : X) (a : R) (p : Pad) :=
  (c.S a x, if p = off then d else c.blank, off)

def rev (y : X) (b : R) (_ : Pad) :=
  (c.P b y, if c.tag y then c.blank else b, off)

theorem exact_edges (d : R) (x y : X) (a b : R) (p q : Pad) :
    (c.fwd d x a p = (y, b, q) ∧ c.rev y b q = (x, a, p)) ↔
    (c.S d x = y ∧ c.P d y = x ∧
      a = c.expected d x ∧ b = c.expected d y ∧ p = off ∧ q = off) := by
  simp only [fwd, rev, Prod.mk.injEq]
  constructor
  · rintro ⟨⟨fs, mb, pq⟩, back, ma, pp⟩
    subst p q
    simp only [↓reduceIte] at mb
    subst b
    have hy : c.start y = false := fs ▸ c.clear a x
    have ht : c.tag y = c.start x := fs ▸ c.setTag a x
    rw [ht] at ma
    refine ⟨?_, back, ma.symm, ?_, rfl, rfl⟩
    · cases hx : c.start x
      · simp [hx] at ma
        rw [ma]
        exact fs
      · exact c.clean a d x y fs back hx d
    · simp [expected, hy]
  · rintro ⟨fs, back, rfl, rfl, rfl, rfl⟩
    have hy : c.start y = false := fs ▸ c.clear d x
    have ht : c.tag y = c.start x := fs ▸ c.setTag d x
    have h : c.S (c.expected d x) x = y := by
      cases hx : c.start x
      · simpa [expected, hx] using fs
      · exact c.clean d d x y fs back hx _
    rw [h]
    simp [expected, hy, ht, back]

theorem source_reverse (u : X) (hu : c.start u = true) (ht : c.tag u = false)
    (hp : c.P c.blank u = u) (d : R) :
    c.rev u (c.expected d u) off = (u, c.expected d u, off) := by
  simp [rev, expected, hu, ht, hp]

end Core
#print axioms Core.exact_edges
#print axioms Core.source_reverse
end SingleCopy
