import Std

/-!
Short traces on marked actions. The two local finite facts are inputs,
checked for the fifteen double transpositions by trace_check.py.
No topology, complexity bounds or group classification are axiomatized here.
-/

namespace ShortTraces

variable {I V G : Type}

def sameReadings (p : V → V → Nat) (t : V → V → V → Nat) (x y : I → V) : Prop :=
  (∀ i j, p (x i) (x j) = p (y i) (y j)) ∧
  (∀ i j k, t (x i) (x j) (x k) = t (y i) (y j) (y k))

/-- A generating triple is recognizable and the six additional readings
separate a fourth letter. This suffices for arbitrary tuples. -/
theorem align (p : V → V → Nat) (t : V → V → V → Nat) (act : G → V → V)
    (ip : ∀ g a b, p (act g a) (act g b) = p a b)
    (it : ∀ g a b c, t (act g a) (act g b) (act g c) = t a b c)
    (gen : V → V → V → Prop)
    (identify : ∀ a b c u v w, gen a b c →
      p a b = p u v → p a c = p u w → p b c = p v w → t a b c = t u v w →
      ∃ g, act g u = a ∧ act g v = b ∧ act g w = c)
    (separate : ∀ a b c d e, gen a b c →
      p a d = p a e → p b d = p b e → p c d = p c e →
      t a b d = t a b e → t a c d = t a c e → t b c d = t b c e → d = e)
    (x y : I → V) (anchor : ∃ i j k, gen (x i) (x j) (x k))
    (h : sameReadings p t x y) :
    ∃ g, ∀ l, act g (y l) = x l := by
  obtain ⟨i, j, k, hgen⟩ := anchor
  obtain ⟨g, hi, hj, hk⟩ := identify _ _ _ _ _ _ hgen
    (h.1 i j) (h.1 i k) (h.1 j k) (h.2 i j k)
  refine ⟨g, fun l => ?_⟩
  symm
  apply separate _ _ _ _ _ hgen
  · rw [h.1 i l, ← hi, ip]
  · rw [h.1 j l, ← hj, ip]
  · rw [h.1 k l, ← hk, ip]
  · rw [h.2 i j l, ← hi, ← hj, it]
  · rw [h.2 i k l, ← hi, ← hk, it]
  · rw [h.2 j k l, ← hj, ← hk, it]

variable {A B : Type}

/-- R matches entire orbits. The source labels generate and have trivial
stabilizer. The target labels need neither assumption. -/
structure Match (R : A → B → Prop) (sa : G → A → A) (sb : G → B → B)
    (act : G → V → V) (x : A → I → V) (y : B → I → V) : Prop where
  left : ∀ a, ∃ b, R a b
  right : ∀ b, ∃ a, R a b
  oneOrbit : ∀ a b c, R a b → R a c → ∃ g, sb g b = c
  moveB : ∀ a b g, R a b → R a (sb g b)
  moveA : ∀ a b g, R a b → R (sa g a) b
  obsA : ∀ g a i, x (sa g a) i = act g (x a i)
  obsB : ∀ g b i, y (sb g b) i = act g (y b i)
  faithful : ∀ a a', (∀ i, x a i = x a' i) → a = a'
  free : ∀ a g, (∀ i, act g (x a i) = x a i) → ∀ b, sb g b = b

/-- Only target orbit uniqueness is required. The inverse direction and
equivariance follow from exact alignment on generators. -/
theorem lift (R : A → B → Prop) (sa : G → A → A) (sb : G → B → B)
    (act : G → V → V) (x : A → I → V) (y : B → I → V)
    (h : Match R sa sb act x y)
    (inv : ∀ g, ∃ u, ∀ v, act u (act g v) = v)
    (alignable : ∀ a b, R a b → ∃ g, ∀ i, act g (y b i) = x a i) :
    ∃ (f : A → B) (d : B → A),
      (∀ a, R a (f a) ∧ ∀ i, y (f a) i = x a i) ∧
      (∀ a, d (f a) = a) ∧ (∀ b, f (d b) = b) ∧
      (∀ g a, f (sa g a) = sb g (f a)) ∧
      (∀ g b, d (sb g b) = sa g (d b)) := by
  have forward : ∀ a, ∃ b, R a b ∧ ∀ i, y b i = x a i := by
    intro a
    obtain ⟨b, hab⟩ := h.left a
    obtain ⟨g, hg⟩ := alignable a b hab
    exact ⟨sb g b, h.moveB a b g hab, fun i => (h.obsB g b i).trans (hg i)⟩
  have back : ∀ b, ∃ a, ∀ i, x a i = y b i := by
    intro b
    obtain ⟨a, hab⟩ := h.right b
    obtain ⟨g, hg⟩ := alignable a b hab
    obtain ⟨u, hu⟩ := inv g
    exact ⟨sa u a, fun i => by rw [h.obsA, ← hg i, hu]⟩
  let f a := Classical.choose (forward a)
  let d b := Classical.choose (back b)
  have hf : ∀ a, R a (f a) ∧ ∀ i, y (f a) i = x a i :=
    fun a => Classical.choose_spec (forward a)
  have hd : ∀ b i, x (d b) i = y b i := fun b => Classical.choose_spec (back b)
  have unique : ∀ a b, R a b → (∀ i, y b i = x a i) → f a = b := by
    intro a b hab hobs
    obtain ⟨g, hg⟩ := h.oneOrbit a _ b (hf a).1 hab
    have fix : ∀ i, act g (x a i) = x a i := by
      intro i
      rw [← (hf a).2 i, ← h.obsB, hg, hobs, (hf a).2]
    exact (h.free a g fix (f a)).symm.trans hg
  have eqv : ∀ g a, f (sa g a) = sb g (f a) := by
    intro g a
    apply unique _ _ (h.moveB _ _ g (h.moveA a _ g (hf a).1))
    intro i
    rw [h.obsB, h.obsA, (hf a).2]
  refine ⟨f, d, hf, ?_, ?_, eqv, ?_⟩
  · intro a
    exact h.faithful _ _ (fun i => (hd (f a) i).trans ((hf a).2 i))
  · intro b
    obtain ⟨a, hab⟩ := h.right b
    obtain ⟨g, hg⟩ := alignable a b hab
    obtain ⟨u, hu⟩ := inv g
    have hback : sa u a = d b :=
      h.faithful _ _ (fun i => by rw [h.obsA, ← hg i, hu, hd])
    have hmatched := h.moveA _ _ u hab
    rw [hback] at hmatched
    exact unique _ _ hmatched (fun i => (hd b i).symm)
  · intro g b
    exact h.faithful _ _ (fun i => by rw [hd, h.obsB, h.obsA, hd])

#print axioms align
#print axioms lift
end ShortTraces
