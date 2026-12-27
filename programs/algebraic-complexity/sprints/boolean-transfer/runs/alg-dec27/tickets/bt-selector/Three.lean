import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace ThreeBranches
abbrev Bit := ZMod 2

/-- On an odd set, the parity of either part is one exactly for the
value given by the sum over the set. This needs no linearity. -/
theorem preferred {ι : Type} (s : Finset ι) (p : ι → Bit)
    (odd : (s.card : Bit) = 1) (b : Bit) :
    (∑ x ∈ s, if p x = b then (1 : Bit) else 0) = 1 ↔ ∑ x ∈ s, p x = b := by
  have ident : ∀ x y : Bit, (if x = y then (1 : Bit) else 0) = 1 + y + x := by decide
  simp only [ident, Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, odd, one_mul]
  exact (show ∀ i j : Bit, 1 + i + j = 1 ↔ j = i by decide) _ _

/-- The three positions are A, B and A+B. Each row space contains
zero, one or all three of their directions. -/
structure Vote where
  a : Prop
  b : Prop
  c : Prop
  ab : a → b → c
  bc : b → c → a
  ac : a → c → b
  i : Bit
  j : Bit

def Can (p q r : Prop) (u v w : Bit) : Prop :=
  ∃ x : Bit, (p → u = x) ∧ (q → v = x) ∧ (r → w = x)

theorem two_if_blocked {p q r : Prop} {u v w : Bit} (h : ¬ Can p q r u v w) :
    (p ∨ q) ∧ (p ∨ r) ∧ (q ∨ r) := by
  refine ⟨?_, ?_, ?_⟩
  · by_contra hn
    exact h ⟨w, fun a => (hn (.inl a)).elim, fun b => (hn (.inr b)).elim, fun _ => rfl⟩
  · by_contra hn
    exact h ⟨v, fun a => (hn (.inl a)).elim, fun _ => rfl, fun c => (hn (.inr c)).elim⟩
  · by_contra hn
    exact h ⟨u, fun _ => rfl, fun b => (hn (.inl b)).elim, fun c => (hn (.inr c)).elim⟩

theorem orient (p q r : Vote) (na : ¬ p.a)
    (hb : ¬ (p.b ∧ q.b ∧ r.b)) (hc : ¬ (p.c ∧ q.c ∧ r.c))
    (a : ¬ Can p.a q.a r.a p.i q.i r.i)
    (b : ¬ Can p.b q.b r.b p.j q.j r.j)
    (c : ¬ Can p.c q.c r.c (p.i+p.j) (q.i+q.j) (r.i+r.j)) : False := by
  obtain ⟨qa,ra⟩ : q.a ∧ r.a :=
    ⟨(two_if_blocked a).1.resolve_left na, (two_if_blocked a).2.1.resolve_left na⟩
  have nb : ¬ p.b := by
    intro pb
    have nc : ¬ p.c := fun pc => na (p.bc pb pc)
    exact hb ⟨pb, q.ac qa ((two_if_blocked c).1.resolve_left nc),
      r.ac ra ((two_if_blocked c).2.1.resolve_left nc)⟩
  have nc : ¬ p.c := fun pc => hc ⟨pc, q.ab qa ((two_if_blocked b).1.resolve_left nb),
    r.ab ra ((two_if_blocked b).2.1.resolve_left nb)⟩
  have dich : ∀ i j k l : Bit, i = k ∨ j = l ∨ i+j = k+l := by decide
  rcases dich q.i q.j r.i r.j with e | e | e
  · exact a ⟨r.i, fun h => (na h).elim, fun _ => e, fun _ => rfl⟩
  · exact b ⟨r.j, fun h => (nb h).elim, fun _ => e, fun _ => rfl⟩
  · exact c ⟨r.i+r.j, fun h => (nc h).elim, fun _ => e, fun _ => rfl⟩

theorem rotate {p q r : Prop} {u v w : Bit} (h : ¬ Can p q r u v w) :
    ¬ Can q r p v w u := by
  rintro ⟨x, a, b, c⟩
  exact h ⟨x,c,a,b⟩

/-- If there is no common direction, there is a single compatible
constant for some nonzero combination of the two port forms. -/
theorem plane (p q r : Vote) (ha : ¬ (p.a ∧ q.a ∧ r.a))
    (hb : ¬ (p.b ∧ q.b ∧ r.b)) (hc : ¬ (p.c ∧ q.c ∧ r.c)) :
    Can p.a q.a r.a p.i q.i r.i ∨ Can p.b q.b r.b p.j q.j r.j ∨
    Can p.c q.c r.c (p.i+p.j) (q.i+q.j) (r.i+r.j) := by
  by_contra h
  have a := mt Or.inl h
  have b := mt (fun x => Or.inr (Or.inl x)) h
  have c := mt (fun x => Or.inr (Or.inr x)) h
  by_cases pa : p.a
  · by_cases qa : q.a
    · exact orient r p q (fun ra => ha ⟨pa,qa,ra⟩)
        (fun ⟨x,y,z⟩ => hb ⟨y,z,x⟩) (fun ⟨x,y,z⟩ => hc ⟨y,z,x⟩)
        (rotate (rotate a)) (rotate (rotate b)) (rotate (rotate c))
    · exact orient q r p qa (fun ⟨x,y,z⟩ => hb ⟨z,x,y⟩) (fun ⟨x,y,z⟩ => hc ⟨z,x,y⟩)
        (rotate a) (rotate b) (rotate c)
  · exact orient p q r pa hb hc a b c

#print axioms ThreeBranches.preferred
#print axioms ThreeBranches.plane
end ThreeBranches
