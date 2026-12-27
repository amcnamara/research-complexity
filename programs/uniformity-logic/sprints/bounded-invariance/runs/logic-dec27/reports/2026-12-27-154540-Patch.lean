import Std

/- Local two-deletion lemma for the bipartite face patch. A path built
   here uses only live vertices and ends at a live attachment port. -/
namespace FacePatch

variable {V : Type} (edge : V → V → Prop) (port gone : V → Prop)

inductive Escape : V → Prop
  | stop {x : V} : ¬ gone x → port x → Escape x
  | step {x y : V} : ¬ gone x → edge x y → Escape y → Escape x

def Budget : Prop :=
  ∀ x y z, x ≠ y → x ≠ z → y ≠ z → gone x → gone y → gone z → False

-- The center has three disjoint two-step paths to ports.
theorem center {c : V} (v u : Fin 3 → V)
    (live : ¬ gone c) (budget : Budget gone)
    (separate : ∀ i j, i ≠ j → ∀ a b, (a = v i ∨ a = u i) →
      (b = v j ∨ b = u j) → a ≠ b)
    (paths : ∀ i, edge c (v i) ∧ edge (v i) (u i) ∧ port (u i)) :
    Escape edge port gone c := by
  classical
  by_cases good : ∃ i, ¬ gone (v i) ∧ ¬ gone (u i)
  · obtain ⟨i, hv, hu⟩ := good
    obtain ⟨a, b, p⟩ := paths i
    exact .step live a (.step hv b (.stop hu p))
  have hit (i) : ∃ a, (a = v i ∨ a = u i) ∧ gone a := by
    by_cases h : gone (v i)
    · exact ⟨v i, .inl rfl, h⟩
    by_cases h' : gone (u i)
    · exact ⟨u i, .inr rfl, h'⟩
    exact (good ⟨i,h,h'⟩).elim
  obtain ⟨x,hx,dx⟩ := hit 0
  obtain ⟨y,hy,dy⟩ := hit 1
  obtain ⟨z,hz,dz⟩ := hit 2
  exact (budget x y z (separate 0 1 (by decide) x y hx hy)
    (separate 0 2 (by decide) x z hx hz)
    (separate 1 2 (by decide) y z hy hz) dx dy dz).elim

-- The two ports flanking a non-port cycle vertex cannot both be lost
-- along with its center. This also covers a cycle with just three ports.
theorem flank {v a b c : V}
    (live : ¬ gone v) (budget : Budget gone)
    (ab : a ≠ b) (ac : a ≠ c) (bc : b ≠ c)
    (pa : port a) (pb : port b)
    (ea : edge v a) (eb : edge v b) (ec : edge v c)
    (hub : ¬ gone c → Escape edge port gone c) : Escape edge port gone v := by
  by_cases ha : gone a
  · by_cases hb : gone b
    · exact .step live ec (hub (budget a b c ab ac bc ha hb))
    exact .step live eb (.stop hb pb)
  exact .step live ea (.stop ha pa)

-- t = 2^r. The degree sum in the connected old ball bounds the number
-- of missing incidences. Patch size and all tree estimates are explicit inputs.
theorem size {t h e s p : Nat}
    (tree : h + 2 ≤ 3*t) (connected : h ≤ e+1)
    (cubic : 2*e + s = 3*h) (added : 3*p ≤ 7*s) :
    h + p + 2 ≤ 10*t := by
  omega

-- d is the sum of the orders of 2*k copies less two per copy.
theorem filler {n d k C : Nat} (evenN : n % 2 = 0) (evenD : d % 2 = 0)
    (copies : d ≤ 2*k*C) (room : 2*k*C + 12 ≤ n) :
    12 ≤ n-d ∧ (n-d)%2 = 0 ∧ d + (n-d) = n := by
  omega

#print axioms center
#print axioms flank
#print axioms size
#print axioms filler
end FacePatch
