import Std

/- One coordinate of a slope on an open linear piece.
   The PL geometry and the one-cut hypothesis are supplied by the proof.
   Int here represents the entire signed coordinate, before reduction. -/
namespace Transport

structure Pair where
  pos : Int
  neg : Int

def net (p : Pair) := p.pos - p.neg
def sub (p q : Pair) : Pair := ⟨p.pos + q.neg, p.neg + q.pos⟩
def slot (a b : Pair) := (a.pos + b.neg) + (a.neg + b.neg)

/-- For one shifted evaluation, a is the old slope coordinate, t the
    signed dot product with v and r a guard slope coordinate. -/
theorem pull (k r a t : Int) (hr : r % 2 = 0) :
    (k*a + r*t) % 2 = (k % 2 * (a % 2)) % 2 := by
  rw [Int.add_emod, Int.mul_emod k a 2, Int.mul_emod r t 2, hr]
  simp

theorem odd_pull (k r a t : Int) (hk : k % 2 = 1) (hr : r % 2 = 0) :
    (k*a + r*t) % 2 = a % 2 := by
  rw [pull k r a t hr, hk]
  simp

/-- The physical positive entry and its cross sum both inherit the
    original residue, since both negative slopes are even. -/
theorem physical (p q : Pair) (k r a t : Int) (hk : k % 2 = 1)
    (hr : r % 2 = 0) (hp : net p = k*a + r*t)
    (h₁ : p.neg % 2 = 0) (h₂ : q.neg % 2 = 0) :
    p.pos % 2 = a % 2 ∧ (p.pos + q.neg) % 2 = a % 2 := by
  have e := odd_pull k r a t hk hr
  rw [← hp] at e
  unfold net at e
  omega

theorem even_pull (k r a t : Int) (hk : k % 2 = 1) (hr : r % 2 = 0) :
    ((k+1)*a + r*t) % 2 = 0 := by
  have h : (k+1) % 2 = 0 := by omega
  rw [pull (k+1) r a t hr, h]
  simp

/-- The other sign's correction b may be arbitrary. The consecutive
    samples e,o may use unrelated optimizing slopes c,a. -/
theorem closing_slot (k r a c t z : Int) (e o b : Pair) (hk : k % 2 = 1)
    (hr : r % 2 = 0) (he : net e = (k+1)*c + r*z)
    (ho : net o = k*a + r*t) :
    slot (sub e o) b % 2 = a % 2 := by
  have ev := even_pull k r c z hk hr
  have od := odd_pull k r a t hk hr
  rw [← he] at ev
  rw [← ho] at od
  unfold net at ev od
  simp only [slot, sub]
  omega

/-- Common-denominator coordinates along a displacement line.
    lo and hi absorb the factor K. The two strict inequalities on
    r are the rescaled Lipschitz hypothesis. -/
theorem both_ordered (lo hi a b : Int)
    (h₁ : a-b < hi-lo) (h₂ : b-a < hi-lo) :
    lo-a < hi-b ∧ lo+a < hi+b := by omega

variable {G : Type}

/-- All bits in the two blocks are physical maximum jump bits.
    t s is the change bit of slot s. -/
theorem isolated (root : G) (row : Bool → G → Bool) (t : Bool → Bool)
    (pulls : ∀ s, t s = row s root)
    (terminal : ∀ s g, row s root = true → row s g = true → g = root)
    (separated : ∀ s g h, row s g = true → row (!s) h = false)
    (s : Bool) (test : t s = true) :
    ∀ b g, row b g = true ↔ b = s ∧ g = root := by
  have r : row s root = true := (pulls s).symm.trans test
  intro b g
  constructor
  · intro e
    have same : b = s := by
      by_cases h : b = s
      · exact h
      · have flip : b = (!s) := (show ∀ x y : Bool, x ≠ y → x = (!y) by decide) b s h
        rw [flip, separated s root g r] at e
        contradiction
    subst b
    exact ⟨rfl, terminal s g r e⟩
  · rintro ⟨rfl,rfl⟩
    exact r

/-- No dependency between the two inherited spans and the available
    root units. x,y are arbitrary old block sums, zero at the old root. -/
theorem block_unique [DecidableEq G] (root : G) (x y : Bool → G → Bool)
    (a b : Bool → Bool) (hx : ∀ s, x s root = false) (hy : ∀ s, y s root = false)
    (eq : ∀ s i, (x s i ^^ (if i = root then a s else false)) =
                 (y s i ^^ (if i = root then b s else false))) :
    a = b ∧ x = y := by
  have h : a = b := by
    funext s
    simpa [hx s, hy s] using eq s root
  refine ⟨h, ?_⟩
  subst b
  funext s i
  exact (show ∀ u v w : Bool, (u ^^ w) = (v ^^ w) → u = v by decide) _ _ _ (eq s i)

#print axioms pull
#print axioms odd_pull
#print axioms physical
#print axioms even_pull
#print axioms closing_slot
#print axioms both_ordered
#print axioms isolated
#print axioms block_unique
end Transport
