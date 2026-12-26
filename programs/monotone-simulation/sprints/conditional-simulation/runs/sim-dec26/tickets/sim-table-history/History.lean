import Std.Tactic

/- The guard is the conjunction of (g_i ∨ u_i), with the g_i increasing
   in the raw input and the earlier formal bits. The signed answer has an
   independent raw negative port. Its formal signs are genuine. -/
namespace HistoryCut

abbrev Word (I : Type) := I → Prop
variable {I : Type} {q : Nat}

def Inside (a b : Word I) : Prop := ∀ i, a i → b i

structure Prefix (I : Type) (q : Nat) where
  gate : Fin q → Word I → Word (Fin q) → Prop
  out : Word I → Word (Fin q)
  neg : ∀ x i, out x i ↔ ¬ gate i x (out x)
  pos : ∀ i {x y u v}, Inside x y → (∀ j : Fin q, j.val < i.val → u j → v j) →
    gate i x u → gate i y v

variable (p : Prefix I q)

def guard (x : Word I) (u : Word (Fin q)) : Prop :=
  ∀ i, p.gate i x u ∨ u i

theorem actual (x : Word I) : guard p x (p.out x) := by
  intro i
  by_cases e : p.gate i x (p.out x)
  · exact Or.inl e
  · exact Or.inr ((p.neg x i).mpr e)

theorem increase {x y : Word I} {u : Word (Fin q)} (le : Inside x y)
    (g : guard p x u) : guard p y u := by
  intro i
  exact (g i).imp_left (p.pos i le (fun _ _ h => h))

theorem recover {x y : Word I} (le : Inside y x)
    (g : guard p y (p.out x)) : p.out y = p.out x := by
  have step : ∀ n : Nat, ∀ i : Fin q, i.val < n → (p.out y i ↔ p.out x i) := by
    intro n
    induction n with
    | zero => intro i hi; omega
    | succ n ih =>
      intro i hi
      have eq : ∀ j : Fin q, j.val < i.val → (p.out y j ↔ p.out x j) :=
        fun j hj => ih j (by omega)
      constructor
      · intro h
        rcases g i with hgo | hu
        · have hgy := p.pos i (show Inside y y from fun _ a => a)
            (fun j hj => (eq j hj).mpr) hgo
          exact False.elim (((p.neg y i).mp h) hgy)
        · exact hu
      · intro h
        apply (p.neg y i).mpr
        intro hgy
        exact ((p.neg x i).mp h) (p.pos i le (fun j hj => (eq j hj).mp) hgy)
  funext i
  exact propext (step q i i.isLt)

theorem interval {s y x : Word I} (sy : Inside s y) (yx : Inside y x)
    (enabled : guard p s (p.out x)) : p.out y = p.out x :=
  recover p yx (increase p sy enabled)

theorem jumpForces {s x : Word I} (sx : Inside s x) (enabled : guard p s (p.out x))
    (jump : ∀ i, x i → p.out (fun j => x j ∧ j ≠ i) ≠ p.out x) : s = x := by
  funext i
  apply propext
  refine ⟨sx i, fun xi => ?_⟩
  apply Classical.byContradiction
  intro no
  apply jump i xi
  apply interval p (s := s) _ (fun _ h => h.1) enabled
  intro j h
  exact ⟨sx j h, fun e => no (e ▸ h)⟩

def erase (x t : Word I) : Word I := fun i => x i ∧ ¬ t i

variable (H : Word I → Word I → Word (Fin q) → Prop) (F : Word I → Prop)

def hit (x t : Word I) : Prop :=
  guard p (erase x t) (p.out x) ∧ H (erase x t) t (p.out x)

def covers (z t : Word I) : Prop :=
  (∀ i, z i → ¬ t i) ∧ H z t (p.out z)

def minimal (z : Word I) : Prop :=
  F z ∧ ∀ y, Inside y z → p.out y = p.out z → F y → y = z

variable (genuine : ∀ x, H x (fun i => ¬ x i) (p.out x) ↔ F x)
  (positive : ∀ {x y a b u}, Inside x y → Inside a b → H x a u → H y b u)

include genuine positive in
theorem restore {x t : Word I} (h : hit p H x t) :
    p.out (erase x t) = p.out x ∧ F (erase x t) := by
  have e := recover p (show Inside (erase x t) x from fun _ a => a.1) h.1
  refine ⟨e, (genuine _).mp ?_⟩
  rw [e]
  exact positive (fun _ a => a) (fun _ ht hy => hy.2 ht) h.2

include positive in
theorem liftHit {z x t : Word I} (zx : Inside z x) (eq : p.out z = p.out x)
    (c : covers p H z t) : hit p H x t := by
  have sub : Inside z (erase x t) := fun i h => ⟨zx i h, c.1 i h⟩
  unfold hit
  rw [← eq]
  exact ⟨increase p sub (actual p z), positive sub (fun _ h => h) c.2⟩

include genuine positive in
theorem maskCriterion {A : Type} (masks : A → Word I)
    (up : ∀ {x y}, Inside x y → F x → F y)
    (below : ∀ x, F x → ∃ z, Inside z x ∧ p.out z = p.out x ∧ minimal p F z) :
    (∀ x, (∃ a, hit p H x (masks a)) ↔ F x) ↔
    (∀ z, minimal p F z → ∃ a, covers p H z (masks a)) := by
  constructor
  · intro exactness z hz
    obtain ⟨a, ha⟩ := (exactness z).mpr hz.1
    obtain ⟨eq, yes⟩ := restore p H F genuine positive ha
    have e := hz.2 _ (fun _ h => h.1) eq yes
    refine ⟨a, ?_, ?_⟩
    · intro i zi
      have zi' : erase z (masks a) i := by rw [e]; exact zi
      exact zi'.2
    · have masked := ha.2
      rw [e] at masked
      exact masked
  · intro cov x
    constructor
    · rintro ⟨a, h⟩
      have yes := (restore p H F genuine positive h).2
      exact up (fun _ t => t.1) yes
    · intro yes
      obtain ⟨z, zx, eq, hz⟩ := below x yes
      obtain ⟨a, c⟩ := cov z hz
      exact ⟨a, liftHit p H positive zx eq c⟩

#print axioms recover
#print axioms jumpForces
#print axioms liftHit
#print axioms maskCriterion

end HistoryCut
