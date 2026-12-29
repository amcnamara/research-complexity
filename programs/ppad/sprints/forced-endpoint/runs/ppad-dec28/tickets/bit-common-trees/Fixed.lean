import Std

/- A simultaneous fixed-point test for an arbitrary collection of local checks.
   Tags are 00, 01, 10, 11 in the order below. -/
namespace FixedEndpoint

inductive Tag where
  | start | middle | red | spare
  deriving DecidableEq

open Tag

variable {V E : Type}
abbrev Word (I : Type) := I → Bool
abbrev Vertex (V E : Type) := Tag × Word V × Word E × Word E

def zeros : Word V := fun _ => false
def feed (c h : Word E) : Word E := fun e => c e && !h e
def site (t : Tag) : Vertex V E := (t, zeros, zeros, zeros)

theorem feedback (b c h : Word E) :
    b = c ∧ feed c h = h ↔ b = zeros ∧ c = zeros ∧ h = zeros := by
  constructor
  · rintro ⟨rfl, hf⟩
    have hc : b = zeros := by
      funext e
      have he : (b e && !h e) = h e := congrFun hf e
      cases hb : b e <;> cases hh : h e <;> simp_all [zeros]
    subst b
    exact ⟨rfl, rfl, hf.symm⟩
  · rintro ⟨rfl, rfl, rfl⟩
    exact ⟨rfl,rfl⟩

def S (x : Word V) : Vertex V E → Vertex V E
  | (start, _, c, h) => (middle, zeros, zeros, feed c h)
  | (middle, _, c, h) => (red, x, zeros, feed c h)
  | (red, _, c, h) => (start, fun _ => true, zeros, feed c h)
  | (spare, _, c, h) => (start, zeros, zeros, feed c h)

def P (test : Word V → Word E) (v : Vertex V E) : Vertex V E :=
  (if v.1 = red then middle else start, zeros, test v.2.1, v.2.2.2)

variable (x : Word V) (test : Word V → Word E)

theorem source (ht : test zeros = zeros) :
    P test (site start) = site start ∧ S x (site start) = (site middle : Vertex V E) ∧
    P test (site middle) = site start := by
  simp [P, site, ht]
  rfl

/-- Exact list of mutual edges, including all inconsistent check and feedback words. -/
theorem edge (ht : test zeros = zeros) (v w : Vertex V E) :
    S x v = w ∧ P test w = v ↔
    (v = site start ∧ w = site middle) ∨
    (test x = zeros ∧ v = site middle ∧ w = (red,x,zeros,zeros)) := by
  have out : P test (S x v) = v ↔
      v = site start ∨ (test x = zeros ∧ v = site middle) := by
    rcases v with ⟨t,u,c,h⟩
    cases t with
    | start =>
      simp only [P, S, site, Prod.mk.injEq, reduceCtorEq, if_false, true_and, false_and,
        and_false, or_false, feedback]
      simp [ht, eq_comm]
    | middle =>
      simp only [P, S, site, Prod.mk.injEq, reduceCtorEq, if_true, true_and, false_and,
        false_or, feedback]
      simp [and_left_comm, eq_comm]
    | _ => simp [S, P, site]
  constructor
  · rintro ⟨rfl, h⟩
    rcases out.mp h with rfl | ⟨htx,rfl⟩
    · exact .inl ⟨rfl,rfl⟩
    · exact .inr ⟨htx,rfl,rfl⟩
  · rintro (⟨rfl,rfl⟩ | ⟨htx,rfl,rfl⟩)
    · exact ⟨rfl, (source x test ht).2.2⟩
    · exact ⟨rfl, by simp [P,site,htx]⟩

#print axioms feedback
#print axioms source
#print axioms edge
end FixedEndpoint
